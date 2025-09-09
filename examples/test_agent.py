#!/usr/bin/env python3
"""
Test script for Supply Chain Intelligence Agent
Demonstrates local testing and API usage
"""

import sys
import os
import json
from pathlib import Path

# Add src to path for local testing
sys.path.append(str(Path(__file__).parent.parent / 'src'))

from agent.supply_chain_agent import SupplyChainAgent

def test_local_agent():
    """Test the agent locally without AWS dependencies"""
    
    print("🧪 Testing Supply Chain Intelligence Agent locally...")
    print("=" * 60)
    
    # Initialize agent
    agent = SupplyChainAgent()
    
    # Test context
    test_context = {
        'locations': ['Shanghai', 'Rotterdam', 'Los Angeles'],
        'inventory': {
            'electronics_components': {
                'current_stock': 5000,
                'reorder_point': 2000,
                'lead_time_days': 14
            },
            'raw_materials': {
                'current_stock': 8000,
                'reorder_point': 3000,
                'lead_time_days': 21
            }
        },
        'demand_forecast': {
            'next_30_days': {
                'electronics_components': 3500,
                'raw_materials': 4200
            },
            'next_90_days': {
                'electronics_components': 12000,
                'raw_materials': 15000
            }
        }
    }
    
    print("📊 Test Context:")
    print(json.dumps(test_context, indent=2))
    print("\n" + "=" * 60)
    
    try:
        # Run analysis
        print("🔍 Running supply chain analysis...")
        results = agent.analyze_supply_chain_risks(test_context)
        
        print("\n📈 Analysis Results:")
        print("=" * 60)
        print(json.dumps(results, indent=2))
        
        # Test automated actions if any are recommended
        if results.get('automated_actions'):
            print("\n🤖 Testing automated actions...")
            execution_results = agent.execute_automated_actions(results)
            
            print("\n⚡ Execution Results:")
            print("=" * 60)
            print(json.dumps(execution_results, indent=2))
        
        print("\n✅ Local testing completed successfully!")
        
    except Exception as e:
        print(f"\n❌ Error during testing: {str(e)}")
        import traceback
        traceback.print_exc()

def test_api_endpoint(endpoint_url):
    """Test the deployed API endpoint"""
    
    import requests
    
    print(f"🌐 Testing API endpoint: {endpoint_url}")
    print("=" * 60)
    
    # Test payload
    payload = {
        'request_type': 'analyze',
        'locations': ['Shanghai', 'Rotterdam', 'Los Angeles'],
        'current_inventory': {
            'electronics': 5000,
            'materials': 8000
        },
        'demand_forecast': {
            'next_month': 10000
        }
    }
    
    try:
        print("📤 Sending request...")
        response = requests.post(
            endpoint_url,
            json=payload,
            headers={'Content-Type': 'application/json'},
            timeout=30
        )
        
        print(f"📥 Response Status: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print("\n📊 API Response:")
            print("=" * 60)
            print(json.dumps(result, indent=2))
            print("\n✅ API test completed successfully!")
        else:
            print(f"❌ API test failed: {response.text}")
    
    except requests.exceptions.RequestException as e:
        print(f"❌ Request failed: {str(e)}")

def test_individual_services():
    """Test individual services separately"""
    
    print("🔧 Testing individual services...")
    print("=" * 60)
    
    # Test Weather Service
    print("\n🌤️  Testing Weather Service:")
    from agent.services.weather_service import WeatherService
    weather_service = WeatherService()
    weather_data = weather_service.get_supply_chain_weather_risks(['Shanghai', 'Rotterdam'])
    print(json.dumps(weather_data, indent=2))
    
    # Test Market Service
    print("\n📈 Testing Market Service:")
    from agent.services.market_service import MarketService
    market_service = MarketService()
    market_data = market_service.get_commodity_prices_and_trends()
    print(json.dumps(market_data, indent=2))
    
    # Test Supplier Service
    print("\n🏭 Testing Supplier Service:")
    from agent.services.supplier_service import SupplierService
    supplier_service = SupplierService()
    supplier_data = supplier_service.get_supplier_performance_metrics()
    print(json.dumps(supplier_data, indent=2))
    
    # Test News Service
    print("\n📰 Testing News Service:")
    from agent.services.news_service import NewsService
    news_service = NewsService()
    news_data = news_service.get_supply_chain_sentiment()
    print(json.dumps(news_data, indent=2))
    
    print("\n✅ Individual service testing completed!")

def main():
    import argparse
    
    parser = argparse.ArgumentParser(description='Test Supply Chain Intelligence Agent')
    parser.add_argument('--mode', choices=['local', 'api', 'services'], default='local',
                       help='Test mode: local agent, API endpoint, or individual services')
    parser.add_argument('--endpoint', help='API endpoint URL for API testing')
    
    args = parser.parse_args()
    
    if args.mode == 'local':
        test_local_agent()
    elif args.mode == 'api':
        if not args.endpoint:
            print("❌ API endpoint URL required for API testing")
            print("Use: python test_agent.py --mode api --endpoint https://your-api-url")
            sys.exit(1)
        test_api_endpoint(args.endpoint)
    elif args.mode == 'services':
        test_individual_services()

if __name__ == '__main__':
    main()