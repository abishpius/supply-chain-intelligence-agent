#!/usr/bin/env python3
"""
Dashboard Configuration Script
Updates the dashboard with the correct API endpoints after deployment
"""

import json
import boto3
import argparse
from pathlib import Path

def get_stack_outputs(stack_name, region='us-east-1'):
    """Get CloudFormation stack outputs"""
    
    cloudformation = boto3.client('cloudformation', region_name=region)
    
    try:
        response = cloudformation.describe_stacks(StackName=stack_name)
        outputs = response['Stacks'][0].get('Outputs', [])
        
        output_dict = {}
        for output in outputs:
            output_dict[output['OutputKey']] = output['OutputValue']
        
        return output_dict
        
    except Exception as e:
        print(f"Error getting stack outputs: {str(e)}")
        return {}

def update_dashboard_config(api_endpoint, dashboard_url=None):
    """Update dashboard configuration files"""
    
    dashboard_dir = Path(__file__).parent / 'frontend'
    
    # Update config.js
    config_js = f"""
// Auto-generated configuration
window.SUPPLY_CHAIN_API_ENDPOINT = '{api_endpoint}/data';
window.DASHBOARD_CONFIG = {{
    apiEndpoint: '{api_endpoint}',
    dataEndpoint: '{api_endpoint}/data',
    suppliersEndpoint: '{api_endpoint}/suppliers',
    locationsEndpoint: '{api_endpoint}/locations',
    healthEndpoint: '{api_endpoint}/health',
    version: '1.0.0',
    refreshInterval: 300000, // 5 minutes
    autoRefresh: true
}};

console.log('Dashboard configured with API endpoint:', '{api_endpoint}');
"""
    
    config_path = dashboard_dir / 'config.js'
    with open(config_path, 'w') as f:
        f.write(config_js)
    
    print(f"✅ Updated dashboard configuration")
    print(f"   API Endpoint: {api_endpoint}")
    if dashboard_url:
        print(f"   Dashboard URL: {dashboard_url}")
    
    return config_path

def deploy_to_s3(bucket_name, region='us-east-1'):
    """Deploy updated dashboard files to S3"""
    
    s3 = boto3.client('s3', region_name=region)
    dashboard_dir = Path(__file__).parent / 'frontend'
    
    files_to_upload = [
        ('index.html', 'text/html'),
        ('styles.css', 'text/css'),
        ('dashboard.js', 'application/javascript'),
        ('config.js', 'application/javascript')
    ]
    
    for file_name, content_type in files_to_upload:
        file_path = dashboard_dir / file_name
        
        if file_path.exists():
            print(f"📤 Uploading {file_name}...")
            
            s3.upload_file(
                str(file_path),
                bucket_name,
                file_name,
                ExtraArgs={
                    'ContentType': content_type,
                    'CacheControl': 'max-age=300' if file_name == 'config.js' else 'max-age=86400'
                }
            )
        else:
            print(f"⚠️  File not found: {file_name}")
    
    print("✅ Dashboard files uploaded to S3")

def main():
    parser = argparse.ArgumentParser(description='Configure Supply Chain Dashboard')
    parser.add_argument('--stack-name', '-s', required=True,
                       help='CloudFormation stack name')
    parser.add_argument('--region', '-r', default='us-east-1',
                       help='AWS region')
    parser.add_argument('--api-endpoint', '-a',
                       help='API endpoint URL (if not using stack outputs)')
    parser.add_argument('--deploy', '-d', action='store_true',
                       help='Deploy to S3 after configuration')
    
    args = parser.parse_args()
    
    print("🔧 Configuring Supply Chain Intelligence Dashboard")
    print("=" * 60)
    
    # Get stack outputs
    if not args.api_endpoint:
        print(f"📊 Getting stack outputs for: {args.stack_name}")
        outputs = get_stack_outputs(args.stack_name, args.region)
        
        if not outputs:
            print("❌ Failed to get stack outputs")
            return
        
        api_endpoint = outputs.get('DashboardAPIEndpoint')
        dashboard_url = outputs.get('DashboardURL')
        dashboard_bucket = outputs.get('DashboardS3Bucket')
        
        if not api_endpoint:
            print("❌ DashboardAPIEndpoint not found in stack outputs")
            return
    else:
        api_endpoint = args.api_endpoint
        dashboard_url = None
        dashboard_bucket = None
    
    # Update configuration
    config_path = update_dashboard_config(api_endpoint, dashboard_url)
    
    # Deploy to S3 if requested
    if args.deploy:
        if dashboard_bucket:
            print(f"\n🚀 Deploying to S3 bucket: {dashboard_bucket}")
            deploy_to_s3(dashboard_bucket, args.region)
        else:
            print("⚠️  Dashboard bucket not found. Cannot deploy to S3.")
            print("   Use --deploy with stack outputs to enable S3 deployment.")
    
    print("\n🎉 Dashboard configuration completed!")
    
    if dashboard_url:
        print(f"\n🌐 Access your dashboard at: {dashboard_url}")
    
    print("\n💡 Next steps:")
    print("1. Open the dashboard URL in your browser")
    print("2. The dashboard will automatically connect to your API")
    print("3. Monitor your supply chain in real-time!")
    
    # Clean up temporary config file if not deploying
    if not args.deploy and config_path.exists():
        config_path.unlink()

if __name__ == '__main__':
    main()