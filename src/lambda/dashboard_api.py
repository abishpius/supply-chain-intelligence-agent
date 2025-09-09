"""
Dashboard API Lambda Function
Provides optimized endpoints for the dashboard frontend
"""

import json
import boto3
import os
from datetime import datetime, timedelta
import logging
from typing import Dict, Any, List

# Configure logging
logger = logging.getLogger()
logger.setLevel(logging.INFO)

# Import our agent
import sys
sys.path.append('/opt/python')
from agent.supply_chain_agent import SupplyChainAgent

class DashboardAPI:
    def __init__(self):
        self.agent = SupplyChainAgent()
        self.s3 = boto3.client('s3')
        self.bucket_name = os.getenv('S3_BUCKET_NAME', 'supply-chain-intelligence-data')
    
    def get_dashboard_data(self, event_params: Dict[str, Any]) -> Dict[str, Any]:
        """Get comprehensive dashboard data"""
        
        try:
            # Get current analysis
            context = {
                'locations': event_params.get('locations', ['Shanghai', 'Rotterdam', 'Los Angeles']),
                'inventory': event_params.get('inventory', {}),
                'demand_forecast': event_params.get('demand_forecast', {})
            }
            
            current_analysis = self.agent.analyze_supply_chain_risks(context)
            
            # Get historical data for trends
            historical_data = self.get_historical_risk_data()
            
            # Get recent actions
            recent_actions = self.get_recent_actions()
            
            # Combine all data for dashboard
            dashboard_data = {
                'current_analysis': current_analysis,
                'historical_risk_data': historical_data,
                'recent_actions': recent_actions,
                'performance_metrics': self.get_performance_metrics(),
                'alerts': self.get_active_alerts(current_analysis),
                'timestamp': datetime.utcnow().isoformat()
            }
            
            return dashboard_data
            
        except Exception as e:
            logger.error(f"Error getting dashboard data: {str(e)}")
            return self.get_fallback_dashboard_data()
    
    def get_historical_risk_data(self) -> Dict[str, List[float]]:
        """Get historical risk data for trend charts"""
        
        try:
            # In production, this would query S3 for historical analyses
            # For demo, return mock trend data
            
            return {
                'overall': [2.1, 2.3, 1.8, 2.5, 2.2, 1.9, 2.4],
                'weather': [1.2, 1.8, 1.1, 2.1, 1.5, 1.0, 1.7],
                'supplier': [2.0, 2.1, 2.3, 2.0, 2.4, 2.2, 2.1],
                'market': [2.5, 2.2, 2.0, 2.8, 2.3, 2.1, 2.6],
                'dates': self.get_last_7_days()
            }
            
        except Exception as e:
            logger.error(f"Error getting historical data: {str(e)}")
            return {'overall': [], 'weather': [], 'supplier': [], 'market': [], 'dates': []}
    
    def get_recent_actions(self) -> List[Dict[str, Any]]:
        """Get recent automated actions"""
        
        try:
            # Query S3 for recent action logs
            # For demo, return mock data
            
            return [
                {
                    'id': 'action_001',
                    'type': 'Increase Order',
                    'description': 'Increased steel order by 15% due to price volatility forecast',
                    'status': 'executed',
                    'timestamp': (datetime.utcnow() - timedelta(hours=2)).isoformat(),
                    'impact': 'Reduced supply risk by 12%',
                    'cost_impact': 25000
                },
                {
                    'id': 'action_002',
                    'type': 'Switch Supplier',
                    'description': 'Switched electronics supplier due to delivery delays',
                    'status': 'pending',
                    'timestamp': (datetime.utcnow() - timedelta(minutes=30)).isoformat(),
                    'impact': 'Expected delivery improvement: 3 days',
                    'cost_impact': -5000
                },
                {
                    'id': 'action_003',
                    'type': 'Expedite Shipment',
                    'description': 'Expedited critical components shipment from Shanghai',
                    'status': 'executed',
                    'timestamp': (datetime.utcnow() - timedelta(hours=4)).isoformat(),
                    'impact': 'Avoided production delay',
                    'cost_impact': 8000
                }
            ]
            
        except Exception as e:
            logger.error(f"Error getting recent actions: {str(e)}")
            return []
    
    def get_performance_metrics(self) -> Dict[str, Any]:
        """Get key performance metrics"""
        
        try:
            return {
                'total_cost_savings': 125000,
                'risk_reduction_percentage': 18,
                'on_time_delivery_rate': 94.2,
                'supplier_performance_average': 87.5,
                'automated_actions_success_rate': 96.8,
                'average_response_time_minutes': 12,
                'total_suppliers_monitored': 47,
                'active_locations': 12
            }
            
        except Exception as e:
            logger.error(f"Error getting performance metrics: {str(e)}")
            return {}
    
    def get_active_alerts(self, analysis_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Get active alerts based on current analysis"""
        
        alerts = []
        
        try:
            # Check for high-risk conditions
            if analysis_data.get('overall_risk_level') == 'High':
                alerts.append({
                    'id': 'alert_high_risk',
                    'type': 'critical',
                    'title': 'High Supply Chain Risk Detected',
                    'message': 'Multiple risk factors are elevated. Immediate attention required.',
                    'timestamp': datetime.utcnow().isoformat()
                })
            
            # Check weather alerts
            weather_alerts = analysis_data.get('weather_risks', {}).get('severe_weather_alerts', [])
            for weather_alert in weather_alerts:
                alerts.append({
                    'id': f'weather_{weather_alert.get("disruption_type", "unknown")}',
                    'type': 'warning',
                    'title': f'Weather Alert: {weather_alert.get("disruption_type", "Unknown")}',
                    'message': f'Severity: {weather_alert.get("severity", "Unknown")}',
                    'timestamp': datetime.utcnow().isoformat()
                })
            
            # Check supplier alerts
            supplier_health = analysis_data.get('supplier_performance', {}).get('overall_supply_health')
            if supplier_health in ['Poor', 'Concerning']:
                alerts.append({
                    'id': 'alert_supplier_health',
                    'type': 'warning' if supplier_health == 'Concerning' else 'critical',
                    'title': 'Supplier Performance Alert',
                    'message': f'Overall supplier health: {supplier_health}',
                    'timestamp': datetime.utcnow().isoformat()
                })
            
            # Check for automated actions that need approval
            automated_actions = analysis_data.get('automated_actions', [])
            high_value_actions = [a for a in automated_actions if a.get('cost_impact', 0) > 50000]
            
            for action in high_value_actions:
                alerts.append({
                    'id': f'action_approval_{action.get("type", "unknown")}',
                    'type': 'info',
                    'title': 'High-Value Action Requires Approval',
                    'message': f'{action.get("type")}: ${action.get("cost_impact", 0):,} impact',
                    'timestamp': datetime.utcnow().isoformat(),
                    'action_required': True
                })
            
            return alerts
            
        except Exception as e:
            logger.error(f"Error getting alerts: {str(e)}")
            return []
    
    def get_supplier_details(self) -> Dict[str, Any]:
        """Get detailed supplier information for dashboard"""
        
        try:
            from agent.services.supplier_service import SupplierService
            supplier_service = SupplierService()
            
            performance_data = supplier_service.get_supplier_performance_metrics()
            
            # Format for dashboard consumption
            suppliers = []
            for supplier_id, score_data in performance_data.get('supplier_scores', {}).items():
                supplier_details = supplier_service.suppliers_db.get(supplier_id, {})
                
                suppliers.append({
                    'id': supplier_id,
                    'name': supplier_details.get('name', supplier_id),
                    'location': supplier_details.get('location', 'Unknown'),
                    'category': supplier_details.get('category', 'Unknown'),
                    'score': score_data.get('overall_score', 0),
                    'grade': score_data.get('grade', 'N/A'),
                    'on_time_rate': score_data.get('on_time_delivery_rate', 0),
                    'quality_score': score_data.get('average_quality_score', 0),
                    'risk_level': performance_data.get('risk_assessments', {}).get(supplier_id, {}).get('risk_level', 'Unknown'),
                    'contract_value': supplier_details.get('contract_value', 0)
                })
            
            return {
                'suppliers': suppliers,
                'summary': {
                    'total_suppliers': len(suppliers),
                    'average_score': sum(s['score'] for s in suppliers) / len(suppliers) if suppliers else 0,
                    'high_risk_count': len([s for s in suppliers if s['risk_level'] == 'High']),
                    'total_contract_value': sum(s['contract_value'] for s in suppliers)
                }
            }
            
        except Exception as e:
            logger.error(f"Error getting supplier details: {str(e)}")
            return {'suppliers': [], 'summary': {}}
    
    def get_location_status(self) -> Dict[str, Any]:
        """Get status for all monitored locations"""
        
        try:
            locations = ['Shanghai', 'Rotterdam', 'Los Angeles', 'Hamburg', 'Singapore', 'Mumbai', 'Tokyo']
            location_status = {}
            
            for location in locations:
                # In production, this would get real status data
                # For demo, simulate based on location
                if location in ['Shanghai', 'Mumbai']:
                    status = 'warning'
                    issues = ['Port congestion', 'Weather alerts']
                elif location == 'Hamburg':
                    status = 'critical'
                    issues = ['Strike action', 'Capacity constraints']
                else:
                    status = 'operational'
                    issues = []
                
                location_status[location] = {
                    'status': status,
                    'issues': issues,
                    'suppliers_count': len([s for s in ['SUPP001', 'SUPP002', 'SUPP003'] if location in s]),
                    'last_updated': datetime.utcnow().isoformat()
                }
            
            return location_status
            
        except Exception as e:
            logger.error(f"Error getting location status: {str(e)}")
            return {}
    
    def get_fallback_dashboard_data(self) -> Dict[str, Any]:
        """Return fallback data when main analysis fails"""
        
        return {
            'current_analysis': {
                'overall_risk_level': 'Medium',
                'weather_risks': {'overall_risk_level': 'Low', 'severe_weather_alerts': []},
                'supplier_performance': {'overall_supply_health': 'Good'},
                'market_conditions': {'supply_chain_impact': 'Medium'},
                'automated_actions': []
            },
            'historical_risk_data': {
                'overall': [2, 2, 2, 2, 2, 2, 2],
                'weather': [1, 1, 1, 1, 1, 1, 1],
                'supplier': [2, 2, 2, 2, 2, 2, 2],
                'market': [2, 2, 2, 2, 2, 2, 2],
                'dates': self.get_last_7_days()
            },
            'recent_actions': [],
            'performance_metrics': {},
            'alerts': [],
            'timestamp': datetime.utcnow().isoformat(),
            'fallback_mode': True
        }
    
    def get_last_7_days(self) -> List[str]:
        """Get last 7 days as formatted strings"""
        
        days = []
        for i in range(6, -1, -1):
            date = datetime.utcnow() - timedelta(days=i)
            days.append(date.strftime('%Y-%m-%d'))
        return days

def lambda_handler(event, context):
    """
    Dashboard API Lambda handler
    """
    
    try:
        # Parse the request
        http_method = event.get('httpMethod', 'GET')
        path = event.get('path', '/')
        query_params = event.get('queryStringParameters') or {}
        
        # Initialize dashboard API
        dashboard_api = DashboardAPI()
        
        # Route the request
        if path == '/dashboard/data':
            # Main dashboard data endpoint
            data = dashboard_api.get_dashboard_data(query_params)
            
            return {
                'statusCode': 200,
                'headers': {
                    'Content-Type': 'application/json',
                    'Access-Control-Allow-Origin': '*',
                    'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
                    'Access-Control-Allow-Headers': 'Content-Type'
                },
                'body': json.dumps(data, indent=2)
            }
        
        elif path == '/dashboard/suppliers':
            # Supplier details endpoint
            data = dashboard_api.get_supplier_details()
            
            return {
                'statusCode': 200,
                'headers': {
                    'Content-Type': 'application/json',
                    'Access-Control-Allow-Origin': '*'
                },
                'body': json.dumps(data, indent=2)
            }
        
        elif path == '/dashboard/locations':
            # Location status endpoint
            data = dashboard_api.get_location_status()
            
            return {
                'statusCode': 200,
                'headers': {
                    'Content-Type': 'application/json',
                    'Access-Control-Allow-Origin': '*'
                },
                'body': json.dumps(data, indent=2)
            }
        
        elif path == '/dashboard/health':
            # Health check endpoint
            return {
                'statusCode': 200,
                'headers': {
                    'Content-Type': 'application/json',
                    'Access-Control-Allow-Origin': '*'
                },
                'body': json.dumps({
                    'status': 'healthy',
                    'timestamp': datetime.utcnow().isoformat(),
                    'version': '1.0.0'
                })
            }
        
        else:
            # Unknown endpoint
            return {
                'statusCode': 404,
                'headers': {
                    'Content-Type': 'application/json',
                    'Access-Control-Allow-Origin': '*'
                },
                'body': json.dumps({
                    'error': 'Endpoint not found',
                    'available_endpoints': [
                        '/dashboard/data',
                        '/dashboard/suppliers',
                        '/dashboard/locations',
                        '/dashboard/health'
                    ]
                })
            }
    
    except Exception as e:
        logger.error(f"Dashboard API error: {str(e)}")
        
        return {
            'statusCode': 500,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps({
                'error': 'Internal server error',
                'message': str(e),
                'timestamp': datetime.utcnow().isoformat()
            })
        }