#!/usr/bin/env python3
"""
Deployment script for Supply Chain Intelligence Agent
Handles packaging and deployment to AWS
"""

import os
import sys
import json
import zipfile
import boto3
import argparse
from pathlib import Path
import subprocess
import tempfile
import shutil

class SupplyChainDeployer:
    def __init__(self, environment='dev', region='us-east-1'):
        self.environment = environment
        self.region = region
        self.project_name = 'supply-chain-intelligence'
        self.stack_name = f'{self.project_name}-{environment}'
        
        # AWS clients
        self.s3 = boto3.client('s3', region_name=region)
        self.cloudformation = boto3.client('cloudformation', region_name=region)
        self.lambda_client = boto3.client('lambda', region_name=region)
        
        # Paths
        self.root_dir = Path(__file__).parent.parent
        self.src_dir = self.root_dir / 'src'
        self.infrastructure_dir = self.root_dir / 'infrastructure'
        
    def deploy(self, api_keys=None):
        """Main deployment function"""
        
        print(f"🚀 Deploying Supply Chain Intelligence Agent to {self.environment}")
        
        try:
            # Step 1: Create S3 bucket for deployment artifacts
            bucket_name = self.create_deployment_bucket()
            
            # Step 2: Package and upload Lambda function
            function_key = self.package_and_upload_lambda(bucket_name)
            
            # Step 3: Package and upload dependencies layer
            layer_key = self.package_and_upload_layer(bucket_name)
            
            # Step 4: Deploy CloudFormation stack
            self.deploy_cloudformation_stack(bucket_name, function_key, layer_key, api_keys)
            
            # Step 5: Deploy dashboard frontend
            self.deploy_dashboard_frontend()
            
            # Step 6: Get outputs and display
            self.display_deployment_info()
            
            print("✅ Deployment completed successfully!")
            
        except Exception as e:
            print(f"❌ Deployment failed: {str(e)}")
            sys.exit(1)
    
    def create_deployment_bucket(self):
        """Create S3 bucket for deployment artifacts"""
        
        account_id = boto3.client('sts').get_caller_identity()['Account']
        bucket_name = f'{self.project_name}-deployment-{self.environment}-{account_id}'
        
        try:
            # Check if bucket exists
            self.s3.head_bucket(Bucket=bucket_name)
            print(f"📦 Using existing deployment bucket: {bucket_name}")
            
        except self.s3.exceptions.NoSuchBucket:
            # Create bucket
            print(f"📦 Creating deployment bucket: {bucket_name}")
            
            if self.region == 'us-east-1':
                self.s3.create_bucket(Bucket=bucket_name)
            else:
                self.s3.create_bucket(
                    Bucket=bucket_name,
                    CreateBucketConfiguration={'LocationConstraint': self.region}
                )
            
            # Enable versioning
            self.s3.put_bucket_versioning(
                Bucket=bucket_name,
                VersioningConfiguration={'Status': 'Enabled'}
            )
        
        return bucket_name
    
    def package_and_upload_lambda(self, bucket_name):
        """Package Lambda function code and upload to S3"""
        
        print("📦 Packaging Lambda function...")
        
        with tempfile.TemporaryDirectory() as temp_dir:
            temp_path = Path(temp_dir)
            
            # Copy source code
            src_dest = temp_path / 'src'
            shutil.copytree(self.src_dir, src_dest)
            
            # Copy Lambda handlers
            lambda_src = self.src_dir / 'lambda'
            for file in lambda_src.glob('*.py'):
                shutil.copy2(file, temp_path)
            
            # Create zip file
            zip_path = temp_path / 'function.zip'
            with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
                for root, dirs, files in os.walk(temp_path):
                    for file in files:
                        if file.endswith('.zip'):
                            continue
                        file_path = Path(root) / file
                        arcname = file_path.relative_to(temp_path)
                        zipf.write(file_path, arcname)
            
            # Upload to S3
            key = f'lambda/function-{self.environment}.zip'
            print(f"📤 Uploading Lambda function to s3://{bucket_name}/{key}")
            
            self.s3.upload_file(str(zip_path), bucket_name, key)
            
            return key
    
    def package_and_upload_layer(self, bucket_name):
        """Package dependencies layer and upload to S3"""
        
        print("📦 Packaging dependencies layer...")
        
        with tempfile.TemporaryDirectory() as temp_dir:
            temp_path = Path(temp_dir)
            python_path = temp_path / 'python'
            python_path.mkdir()
            
            # Install dependencies
            requirements_file = self.root_dir / 'requirements.txt'
            if requirements_file.exists():
                subprocess.run([
                    sys.executable, '-m', 'pip', 'install',
                    '-r', str(requirements_file),
                    '-t', str(python_path)
                ], check=True)
            
            # Create zip file
            zip_path = temp_path / 'dependencies.zip'
            with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
                for root, dirs, files in os.walk(python_path):
                    for file in files:
                        file_path = Path(root) / file
                        arcname = file_path.relative_to(temp_path)
                        zipf.write(file_path, arcname)
            
            # Upload to S3
            key = f'layers/dependencies-{self.environment}.zip'
            print(f"📤 Uploading dependencies layer to s3://{bucket_name}/{key}")
            
            self.s3.upload_file(str(zip_path), bucket_name, key)
            
            return key
    
    def deploy_cloudformation_stack(self, bucket_name, function_key, layer_key, api_keys):
        """Deploy CloudFormation stack"""
        
        print("🏗️  Deploying CloudFormation stack...")
        
        # Read template
        template_path = self.infrastructure_dir / 'cloudformation-template.yaml'
        with open(template_path, 'r') as f:
            template_body = f.read()
        
        # Update template with S3 references
        template_body = template_body.replace(
            'S3Key: \'lambda/function.zip\'',
            f'S3Key: \'{function_key}\''
        )
        template_body = template_body.replace(
            'S3Key: \'layers/dependencies.zip\'',
            f'S3Key: \'{layer_key}\''
        )
        template_body = template_body.replace(
            'S3Bucket: !Ref SupplyChainDataBucket',
            f'S3Bucket: {bucket_name}'
        )
        
        # Prepare parameters
        parameters = [
            {'ParameterKey': 'Environment', 'ParameterValue': self.environment},
            {'ParameterKey': 'ProjectName', 'ParameterValue': self.project_name}
        ]
        
        if api_keys:
            if api_keys.get('openweather'):
                parameters.append({
                    'ParameterKey': 'OpenWeatherAPIKey',
                    'ParameterValue': api_keys['openweather']
                })
            if api_keys.get('news'):
                parameters.append({
                    'ParameterKey': 'NewsAPIKey',
                    'ParameterValue': api_keys['news']
                })
            if api_keys.get('alphavantage'):
                parameters.append({
                    'ParameterKey': 'AlphaVantageAPIKey',
                    'ParameterValue': api_keys['alphavantage']
                })
        
        try:
            # Check if stack exists
            self.cloudformation.describe_stacks(StackName=self.stack_name)
            
            # Update existing stack
            print(f"🔄 Updating existing stack: {self.stack_name}")
            self.cloudformation.update_stack(
                StackName=self.stack_name,
                TemplateBody=template_body,
                Parameters=parameters,
                Capabilities=['CAPABILITY_NAMED_IAM']
            )
            
            waiter = self.cloudformation.get_waiter('stack_update_complete')
            
        except self.cloudformation.exceptions.ClientError as e:
            if 'does not exist' in str(e):
                # Create new stack
                print(f"🆕 Creating new stack: {self.stack_name}")
                self.cloudformation.create_stack(
                    StackName=self.stack_name,
                    TemplateBody=template_body,
                    Parameters=parameters,
                    Capabilities=['CAPABILITY_NAMED_IAM']
                )
                
                waiter = self.cloudformation.get_waiter('stack_create_complete')
            else:
                raise
        
        # Wait for completion
        print("⏳ Waiting for stack deployment to complete...")
        waiter.wait(StackName=self.stack_name)
    
    def deploy_dashboard_frontend(self):
        """Deploy dashboard frontend to S3"""
        
        print("🌐 Deploying dashboard frontend...")
        
        try:
            # Get dashboard bucket name from stack outputs
            response = self.cloudformation.describe_stacks(StackName=self.stack_name)
            outputs = response['Stacks'][0].get('Outputs', [])
            
            dashboard_bucket = None
            dashboard_api_endpoint = None
            
            for output in outputs:
                if output['OutputKey'] == 'DashboardS3Bucket':
                    dashboard_bucket = output['OutputValue']
                elif output['OutputKey'] == 'DashboardAPIEndpoint':
                    dashboard_api_endpoint = output['OutputValue']
            
            if not dashboard_bucket:
                print("⚠️  Dashboard bucket not found in stack outputs")
                return
            
            # Update dashboard configuration
            dashboard_dir = self.root_dir / 'dashboard' / 'frontend'
            
            # Create config file with API endpoint
            config_js = f"""
// Auto-generated configuration
window.SUPPLY_CHAIN_API_ENDPOINT = '{dashboard_api_endpoint}/data';
window.DASHBOARD_CONFIG = {{
    apiEndpoint: '{dashboard_api_endpoint}',
    environment: '{self.environment}',
    version: '1.0.0'
}};
"""
            
            config_path = dashboard_dir / 'config.js'
            with open(config_path, 'w') as f:
                f.write(config_js)
            
            # Upload dashboard files
            dashboard_files = [
                'index.html',
                'styles.css',
                'dashboard.js',
                'config.js'
            ]
            
            for file_name in dashboard_files:
                file_path = dashboard_dir / file_name
                if file_path.exists():
                    # Determine content type
                    content_type = {
                        '.html': 'text/html',
                        '.css': 'text/css',
                        '.js': 'application/javascript'
                    }.get(file_path.suffix, 'text/plain')
                    
                    print(f"📤 Uploading {file_name}...")
                    
                    self.s3.upload_file(
                        str(file_path),
                        dashboard_bucket,
                        file_name,
                        ExtraArgs={
                            'ContentType': content_type,
                            'CacheControl': 'max-age=300' if file_name == 'config.js' else 'max-age=86400'
                        }
                    )
            
            print("✅ Dashboard frontend deployed successfully!")
            
            # Clean up temporary config file
            if config_path.exists():
                config_path.unlink()
                
        except Exception as e:
            print(f"⚠️  Dashboard deployment failed: {str(e)}")
            print("The main agent is still functional, but dashboard may not work properly.")
    
    def display_deployment_info(self):
        """Display deployment information"""
        
        print("\n🎉 Deployment Information:")
        print("=" * 50)
        
        # Get stack outputs
        response = self.cloudformation.describe_stacks(StackName=self.stack_name)
        outputs = response['Stacks'][0].get('Outputs', [])
        
        for output in outputs:
            key = output['OutputKey']
            value = output['OutputValue']
            description = output.get('Description', '')
            
            print(f"{key}: {value}")
            if description:
                print(f"  {description}")
            print()
        
        print("🔧 Next Steps:")
        print("1. Test the API endpoint with a POST request")
        print("2. Check CloudWatch logs for any issues")
        print("3. Configure Bedrock Agent if needed")
        print("4. Set up monitoring and alerts")

def main():
    parser = argparse.ArgumentParser(description='Deploy Supply Chain Intelligence Agent')
    parser.add_argument('--environment', '-e', default='dev', 
                       choices=['dev', 'staging', 'prod'],
                       help='Deployment environment')
    parser.add_argument('--region', '-r', default='us-east-1',
                       help='AWS region')
    parser.add_argument('--openweather-key', help='OpenWeatherMap API key')
    parser.add_argument('--news-key', help='News API key')
    parser.add_argument('--alphavantage-key', help='Alpha Vantage API key')
    
    args = parser.parse_args()
    
    # Collect API keys
    api_keys = {}
    if args.openweather_key:
        api_keys['openweather'] = args.openweather_key
    if args.news_key:
        api_keys['news'] = args.news_key
    if args.alphavantage_key:
        api_keys['alphavantage'] = args.alphavantage_key
    
    # Deploy
    deployer = SupplyChainDeployer(args.environment, args.region)
    deployer.deploy(api_keys)

if __name__ == '__main__':
    main()