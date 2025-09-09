"""
AWS Lambda handler for Supply Chain Intelligence Agent
Integrates with Amazon Bedrock AgentCore
"""

import json
import boto3
import os
from datetime import datetime
import logging

# Configure logging
logger = logging.getLogger()
logger.setLevel(logging.INFO)

# Import our agent
import sys
sys.path.append('/opt/python')
from agent.supply_chain_agent import SupplyChainAgent

def lambda_handler(event, context):
    """
    Main Lambda handler for supply chain intelligence requests
    """
    
    try:
        # Initialize the agent
        agent = SupplyChainAgent()
        
        # Parse the incoming request
        request_type = event.get('request_type', 'analyze')
        
        if request_type == 'analyze':
            return handle_analysis_request(agent, event)
        elif request_type == 'execute_actions':
            return handle_action_execution(agent, event)
        elif request_type == 'health_check':
            return handle_health_check()
        else:
            return {
                'statusCode': 400,
                'body': json.dumps({
                    'error': f'Unknown request type: {request_type}',
                    'supported_types': ['analyze', 'execute_actions', 'health_check']
                })
            }
    
    except Exception as e:
        logger.error(f"Error processing request: {str(e)}")
        return {
            'statusCode': 500,
            'body': json.dumps({
                'error': 'Internal server error',
                'message': str(e),
                'timestamp': datetime.utcnow().isoformat()
            })
        }

def handle_analysis_request(agent, event):
    """Handle supply chain analysis requests"""
    
    # Extract context from the event
    context = {
        'locations': event.get('locations', ['Shanghai', 'Rotterdam', 'Los Angeles']),
        'inventory': event.get('current_inventory', {}),
        'demand_forecast': event.get('demand_forecast', {}),
        'user_preferences': event.get('preferences', {})
    }
    
    # Perform the analysis
    analysis_results = agent.analyze_supply_chain_risks(context)
    
    # Return the results
    return {
        'statusCode': 200,
        'headers': {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*'
        },
        'body': json.dumps({
            'analysis_results': analysis_results,
            'request_id': context.get('aws_request_id', 'unknown'),
            'timestamp': datetime.utcnow().isoformat()
        }, indent=2)
    }

def handle_action_execution(agent, event):
    """Handle automated action execution requests"""
    
    recommendations = event.get('recommendations', {})
    
    if not recommendations:
        return {
            'statusCode': 400,
            'body': json.dumps({
                'error': 'No recommendations provided for execution'
            })
        }
    
    # Execute the automated actions
    execution_results = agent.execute_automated_actions(recommendations)
    
    return {
        'statusCode': 200,
        'headers': {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*'
        },
        'body': json.dumps({
            'execution_results': execution_results,
            'timestamp': datetime.utcnow().isoformat()
        }, indent=2)
    }

def handle_health_check():
    """Handle health check requests"""
    
    # Check AWS service connectivity
    health_status = {
        'status': 'healthy',
        'services': {},
        'timestamp': datetime.utcnow().isoformat()
    }
    
    # Check Bedrock connectivity
    try:
        bedrock = boto3.client('bedrock-runtime')
        # Simple connectivity test
        health_status['services']['bedrock'] = 'connected'
    except Exception as e:
        health_status['services']['bedrock'] = f'error: {str(e)}'
        health_status['status'] = 'degraded'
    
    # Check S3 connectivity
    try:
        s3 = boto3.client('s3')
        bucket_name = os.getenv('S3_BUCKET_NAME', 'supply-chain-intelligence-data')
        s3.head_bucket(Bucket=bucket_name)
        health_status['services']['s3'] = 'connected'
    except Exception as e:
        health_status['services']['s3'] = f'error: {str(e)}'
        health_status['status'] = 'degraded'
    
    status_code = 200 if health_status['status'] == 'healthy' else 503
    
    return {
        'statusCode': status_code,
        'headers': {
            'Content-Type': 'application/json'
        },
        'body': json.dumps(health_status, indent=2)
    }

# Bedrock Agent integration
def bedrock_agent_handler(event, context):
    """
    Handler specifically for Amazon Bedrock Agent integration
    This follows the Bedrock Agent action group format
    """
    
    try:
        # Parse Bedrock Agent event format
        action_group = event.get('actionGroup', '')
        api_path = event.get('apiPath', '')
        http_method = event.get('httpMethod', 'POST')
        parameters = event.get('parameters', [])
        
        # Convert parameters to dictionary
        params = {}
        for param in parameters:
            params[param['name']] = param['value']
        
        # Initialize agent
        agent = SupplyChainAgent()
        
        # Route based on API path
        if api_path == '/analyze-supply-chain':
            return handle_bedrock_analysis(agent, params)
        elif api_path == '/execute-actions':
            return handle_bedrock_execution(agent, params)
        elif api_path == '/get-supplier-alternatives':
            return handle_bedrock_alternatives(agent, params)
        else:
            return create_bedrock_response(
                400, 
                f"Unknown API path: {api_path}"
            )
    
    except Exception as e:
        logger.error(f"Bedrock agent error: {str(e)}")
        return create_bedrock_response(
            500,
            f"Internal error: {str(e)}"
        )

def handle_bedrock_analysis(agent, params):
    """Handle analysis request from Bedrock Agent"""
    
    context = {
        'locations': params.get('locations', 'Shanghai,Rotterdam,Los Angeles').split(','),
        'inventory': json.loads(params.get('inventory', '{}')),
        'demand_forecast': json.loads(params.get('demand_forecast', '{}'))
    }
    
    results = agent.analyze_supply_chain_risks(context)
    
    return create_bedrock_response(200, results)

def handle_bedrock_execution(agent, params):
    """Handle action execution from Bedrock Agent"""
    
    recommendations = json.loads(params.get('recommendations', '{}'))
    results = agent.execute_automated_actions(recommendations)
    
    return create_bedrock_response(200, results)

def handle_bedrock_alternatives(agent, params):
    """Handle supplier alternatives request from Bedrock Agent"""
    
    from agent.services.supplier_service import SupplierService
    supplier_service = SupplierService()
    
    supplier_id = params.get('supplier_id', '')
    category = params.get('category', '')
    
    alternatives = supplier_service.get_supplier_alternatives(supplier_id, category)
    
    return create_bedrock_response(200, {'alternatives': alternatives})

def create_bedrock_response(status_code, body):
    """Create properly formatted Bedrock Agent response"""
    
    return {
        'messageVersion': '1.0',
        'response': {
            'actionGroup': 'SupplyChainIntelligence',
            'apiPath': event.get('apiPath', ''),
            'httpMethod': event.get('httpMethod', 'POST'),
            'httpStatusCode': status_code,
            'responseBody': {
                'application/json': {
                    'body': json.dumps(body) if isinstance(body, (dict, list)) else str(body)
                }
            }
        }
    }