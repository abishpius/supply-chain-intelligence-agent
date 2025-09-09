"""
Supply Chain Intelligence Agent
Main agent orchestration using Amazon Bedrock
"""

import json
import boto3
from typing import Dict, List, Any
from datetime import datetime, timedelta
import logging

logger = logging.getLogger(__name__)

class SupplyChainAgent:
    def __init__(self):
        self.bedrock = boto3.client('bedrock-runtime')
        self.s3 = boto3.client('s3')
        self.bucket_name = 'supply-chain-intelligence-data'
        
    def analyze_supply_chain_risks(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Main reasoning function that analyzes all supply chain data
        and makes procurement recommendations
        """
        
        # Gather data from all sources
        weather_risks = self._get_weather_risks(context.get('locations', []))
        market_data = self._get_market_conditions()
        supplier_performance = self._get_supplier_metrics()
        news_sentiment = self._get_supply_chain_news()
        
        # Prepare prompt for Bedrock
        analysis_prompt = self._build_analysis_prompt({
            'weather_risks': weather_risks,
            'market_data': market_data,
            'supplier_performance': supplier_performance,
            'news_sentiment': news_sentiment,
            'current_inventory': context.get('inventory', {}),
            'upcoming_demand': context.get('demand_forecast', {})
        })
        
        # Get AI reasoning from Bedrock
        response = self._call_bedrock_model(analysis_prompt)
        
        # Parse and structure the response
        recommendations = self._parse_recommendations(response)
        
        # Store analysis for historical tracking
        self._store_analysis_results(recommendations)
        
        return recommendations
    
    def _build_analysis_prompt(self, data: Dict[str, Any]) -> str:
        """Build comprehensive prompt for supply chain analysis"""
        
        prompt = f"""
        You are a Supply Chain Intelligence Agent. Analyze the following data and provide actionable recommendations:

        WEATHER RISKS:
        {json.dumps(data['weather_risks'], indent=2)}

        MARKET CONDITIONS:
        {json.dumps(data['market_data'], indent=2)}

        SUPPLIER PERFORMANCE:
        {json.dumps(data['supplier_performance'], indent=2)}

        NEWS SENTIMENT:
        {json.dumps(data['news_sentiment'], indent=2)}

        CURRENT INVENTORY:
        {json.dumps(data['current_inventory'], indent=2)}

        DEMAND FORECAST:
        {json.dumps(data['upcoming_demand'], indent=2)}

        Please provide:
        1. Risk Assessment (High/Medium/Low for each category)
        2. Specific Disruption Predictions (timeline and impact)
        3. Procurement Recommendations (what to buy, when, from whom)
        4. Cost Impact Analysis
        5. Alternative Supplier Suggestions
        6. Automated Actions to Execute

        Format your response as structured JSON with clear reasoning for each recommendation.
        """
        
        return prompt
    
    def _call_bedrock_model(self, prompt: str) -> str:
        """Call Amazon Bedrock for AI reasoning"""
        
        body = json.dumps({
            "anthropic_version": "bedrock-2023-05-31",
            "max_tokens": 4000,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        })
        
        try:
            response = self.bedrock.invoke_model(
                body=body,
                modelId="anthropic.claude-3-sonnet-20240229-v1:0",
                accept="application/json",
                contentType="application/json"
            )
            
            response_body = json.loads(response.get('body').read())
            return response_body['content'][0]['text']
            
        except Exception as e:
            logger.error(f"Error calling Bedrock: {str(e)}")
            return "{}"
    
    def _get_weather_risks(self, locations: List[str]) -> Dict[str, Any]:
        """Get weather-related supply chain risks"""
        # This will call our weather service
        from .services.weather_service import WeatherService
        weather_service = WeatherService()
        return weather_service.get_supply_chain_weather_risks(locations)
    
    def _get_market_conditions(self) -> Dict[str, Any]:
        """Get market and commodity data"""
        from .services.market_service import MarketService
        market_service = MarketService()
        return market_service.get_commodity_prices_and_trends()
    
    def _get_supplier_metrics(self) -> Dict[str, Any]:
        """Get supplier performance data"""
        from .services.supplier_service import SupplierService
        supplier_service = SupplierService()
        return supplier_service.get_supplier_performance_metrics()
    
    def _get_supply_chain_news(self) -> Dict[str, Any]:
        """Get supply chain news sentiment"""
        from .services.news_service import NewsService
        news_service = NewsService()
        return news_service.get_supply_chain_sentiment()
    
    def _parse_recommendations(self, ai_response: str) -> Dict[str, Any]:
        """Parse and validate AI recommendations"""
        try:
            recommendations = json.loads(ai_response)
            
            # Add metadata
            recommendations['timestamp'] = datetime.utcnow().isoformat()
            recommendations['agent_version'] = '1.0.0'
            
            return recommendations
            
        except json.JSONDecodeError:
            logger.error("Failed to parse AI response as JSON")
            return {
                'error': 'Failed to parse recommendations',
                'raw_response': ai_response,
                'timestamp': datetime.utcnow().isoformat()
            }
    
    def _store_analysis_results(self, results: Dict[str, Any]) -> None:
        """Store analysis results in S3 for historical tracking"""
        try:
            key = f"analyses/{datetime.utcnow().strftime('%Y/%m/%d')}/{datetime.utcnow().isoformat()}.json"
            
            self.s3.put_object(
                Bucket=self.bucket_name,
                Key=key,
                Body=json.dumps(results, indent=2),
                ContentType='application/json'
            )
            
        except Exception as e:
            logger.error(f"Failed to store analysis results: {str(e)}")

    def execute_automated_actions(self, recommendations: Dict[str, Any]) -> Dict[str, Any]:
        """Execute automated procurement actions based on recommendations"""
        
        automated_actions = recommendations.get('automated_actions', [])
        execution_results = []
        
        for action in automated_actions:
            if action.get('type') == 'increase_order':
                result = self._execute_order_increase(action)
            elif action.get('type') == 'switch_supplier':
                result = self._execute_supplier_switch(action)
            elif action.get('type') == 'expedite_shipment':
                result = self._execute_shipment_expedite(action)
            else:
                result = {'status': 'skipped', 'reason': 'Unknown action type'}
            
            execution_results.append({
                'action': action,
                'result': result,
                'timestamp': datetime.utcnow().isoformat()
            })
        
        return {
            'execution_summary': execution_results,
            'total_actions': len(automated_actions),
            'successful_actions': len([r for r in execution_results if r['result'].get('status') == 'success'])
        }
    
    def _execute_order_increase(self, action: Dict[str, Any]) -> Dict[str, Any]:
        """Execute order increase action"""
        # In demo mode, this simulates the action
        # In production, this would integrate with ERP/procurement systems
        
        return {
            'status': 'success',
            'message': f"Increased order for {action.get('item')} by {action.get('quantity')} units",
            'estimated_cost_impact': action.get('cost_impact', 0),
            'supplier': action.get('supplier'),
            'demo_mode': True
        }
    
    def _execute_supplier_switch(self, action: Dict[str, Any]) -> Dict[str, Any]:
        """Execute supplier switch action"""
        return {
            'status': 'success',
            'message': f"Switched supplier for {action.get('item')} from {action.get('old_supplier')} to {action.get('new_supplier')}",
            'estimated_savings': action.get('savings', 0),
            'demo_mode': True
        }
    
    def _execute_shipment_expedite(self, action: Dict[str, Any]) -> Dict[str, Any]:
        """Execute shipment expedite action"""
        return {
            'status': 'success',
            'message': f"Expedited shipment for {action.get('item')} - new delivery date: {action.get('new_delivery_date')}",
            'additional_cost': action.get('expedite_cost', 0),
            'demo_mode': True
        }