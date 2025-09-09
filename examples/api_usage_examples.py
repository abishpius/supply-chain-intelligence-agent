#!/usr/bin/env python3
"""
API Usage Examples for Supply Chain Intelligence Agent
Demonstrates different ways to interact with the deployed agent
"""

import requests
import json
import time
from datetime import datetime

class SupplyChainAPIClient:
    def __init__(self, api_endpoint):
        self.api_endpoint = api_endpoint
        self.session = requests.Session()
        self.session.headers.update({
            'Content-Type': 'application/json',
            'User-Agent': 'SupplyChainAgent-Client/1.0'
        })
    
    def analyze_supply_chain(self, locations=None, inventory=None, demand_forecast=None):
        """Perform supply chain risk analysis"""
        
        payload = {
            'request_type': 'analyze',
            'locations': locations or ['Shanghai', 'Rotterdam', 'Los Angeles'],
            'current_inventory': inventory or {},
            'demand_forecast': demand_forecast or {},
            'timestamp': datetime.utcnow().isoformat()
        }
        
        response = self.session.post(self.api_endpoint, json=payload, timeout=60)
        response.raise_for_status()
        
        return response.json()
    
    def execute_actions(self, recommendations):
        """Execute automated procurement actions"""
        
        payload = {
            'request_type': 'execute_actions',
            'recommendations': recommendations,
            'timestamp': datetime.utcnow().isoformat()
        }
        
        response = self.session.post(self.api_endpoint, json=payload, timeout=30)
        response.raise_for_status()
        
        return response.json()
    
    def health_check(self):
        """Check agent health status"""
        
        payload = {
            'request_type': 'health_check',
            'timestamp': datetime.utcnow().isoformat()
        }
        
        response = self.session.post(self.api_endpoint, json=payload, timeout=10)
        response.raise_for_status()
        
        return response.json()

def example_basic_analysis():
    """Example 1: Basic supply chain analysis"""
    
    print("📊 Example 1: Basic Supply Chain Analysis")
    print("=" * 50)
    
    # Replace with your actual API endpoint
    api_endpoint = "https://your-api-gateway-url/dev/supply-chain"
    client = SupplyChainAPIClient(api_endpoint)
    
    try:
        # Perform basic analysis
        result = client.analyze_supply_chain()
        
        print("✅ Analysis completed successfully!")
        print(f"Overall risk level: {result.get('analysis_results', {}).get('overall_risk_level', 'Unknown')}")
        
        # Display key recommendations
        recommendations = result.get('analysis_results', {}).get('recommendations', [])
        if recommendations:
            print("\n🎯 Key Recommendations:")
            for i, rec in enumerate(recommendations[:3], 1):
                print(f"{i}. {rec}")
        
    except requests.exceptions.RequestException as e:
        print(f"❌ API request failed: {str(e)}")
    except Exception as e:
        print(f"❌ Error: {str(e)}")

def example_detailed_analysis():
    """Example 2: Detailed analysis with inventory and demand data"""
    
    print("\n📈 Example 2: Detailed Analysis with Context")
    print("=" * 50)
    
    api_endpoint = "https://your-api-gateway-url/dev/supply-chain"
    client = SupplyChainAPIClient(api_endpoint)
    
    # Detailed inventory data
    inventory = {
        'electronics_components': {
            'microprocessors': {'stock': 1500, 'reorder_point': 500},
            'memory_modules': {'stock': 3000, 'reorder_point': 1000},
            'sensors': {'stock': 800, 'reorder_point': 300}
        },
        'raw_materials': {
            'steel': {'stock': 50000, 'unit': 'kg', 'reorder_point': 15000},
            'aluminum': {'stock': 25000, 'unit': 'kg', 'reorder_point': 8000},
            'copper': {'stock': 12000, 'unit': 'kg', 'reorder_point': 4000}
        },
        'packaging': {
            'cardboard_boxes': {'stock': 10000, 'reorder_point': 3000},
            'plastic_wrap': {'stock': 500, 'unit': 'rolls', 'reorder_point': 150}
        }
    }
    
    # Demand forecast
    demand_forecast = {
        'next_30_days': {
            'electronics_components': 2000,
            'raw_materials': 35000,
            'packaging': 8000
        },
        'next_90_days': {
            'electronics_components': 7500,
            'raw_materials': 120000,
            'packaging': 25000
        },
        'seasonal_factors': {
            'q4_holiday_boost': 1.3,
            'summer_slowdown': 0.8
        }
    }
    
    # Key supplier locations
    locations = [
        'Shanghai', 'Shenzhen',  # Electronics
        'Rotterdam', 'Hamburg',   # Raw materials
        'Los Angeles', 'Long Beach'  # Packaging & distribution
    ]
    
    try:
        result = client.analyze_supply_chain(
            locations=locations,
            inventory=inventory,
            demand_forecast=demand_forecast
        )
        
        analysis = result.get('analysis_results', {})
        
        print("✅ Detailed analysis completed!")
        print(f"Risk Assessment: {analysis.get('risk_assessment', {})}")
        print(f"Cost Impact: ${analysis.get('cost_impact', 0):,.2f}")
        
        # Show automated actions if any
        automated_actions = analysis.get('automated_actions', [])
        if automated_actions:
            print(f"\n🤖 {len(automated_actions)} automated actions recommended:")
            for action in automated_actions:
                print(f"  • {action.get('type', 'Unknown')}: {action.get('description', 'No description')}")
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")

def example_action_execution():
    """Example 3: Execute automated actions"""
    
    print("\n⚡ Example 3: Execute Automated Actions")
    print("=" * 50)
    
    api_endpoint = "https://your-api-gateway-url/dev/supply-chain"
    client = SupplyChainAPIClient(api_endpoint)
    
    # First, get recommendations
    try:
        analysis_result = client.analyze_supply_chain()
        recommendations = analysis_result.get('analysis_results', {})
        
        # Execute actions if any are recommended
        if recommendations.get('automated_actions'):
            print("🔄 Executing recommended actions...")
            
            execution_result = client.execute_actions(recommendations)
            
            execution_summary = execution_result.get('execution_results', {}).get('execution_summary', [])
            successful_actions = execution_result.get('execution_results', {}).get('successful_actions', 0)
            
            print(f"✅ Executed {successful_actions} actions successfully!")
            
            for action_result in execution_summary:
                action = action_result.get('action', {})
                result = action_result.get('result', {})
                
                print(f"  • {action.get('type', 'Unknown')}: {result.get('status', 'Unknown')}")
                if result.get('message'):
                    print(f"    {result['message']}")
        else:
            print("ℹ️  No automated actions recommended at this time")
    
    except Exception as e:
        print(f"❌ Error: {str(e)}")

def example_monitoring_workflow():
    """Example 4: Continuous monitoring workflow"""
    
    print("\n🔄 Example 4: Continuous Monitoring Workflow")
    print("=" * 50)
    
    api_endpoint = "https://your-api-gateway-url/dev/supply-chain"
    client = SupplyChainAPIClient(api_endpoint)
    
    monitoring_cycles = 3
    
    for cycle in range(1, monitoring_cycles + 1):
        print(f"\n📊 Monitoring Cycle {cycle}/{monitoring_cycles}")
        print("-" * 30)
        
        try:
            # Health check first
            health = client.health_check()
            if health.get('status') != 'healthy':
                print(f"⚠️  System health: {health.get('status')}")
                continue
            
            # Run analysis
            result = client.analyze_supply_chain()
            analysis = result.get('analysis_results', {})
            
            # Check risk levels
            risk_level = analysis.get('overall_risk_level', 'Unknown')
            print(f"Risk Level: {risk_level}")
            
            # Execute high-priority actions automatically
            automated_actions = analysis.get('automated_actions', [])
            high_priority_actions = [
                action for action in automated_actions 
                if action.get('priority') == 'High'
            ]
            
            if high_priority_actions:
                print(f"🚨 Executing {len(high_priority_actions)} high-priority actions...")
                execution_result = client.execute_actions({
                    'automated_actions': high_priority_actions
                })
                print(f"✅ Actions executed: {execution_result.get('execution_results', {}).get('successful_actions', 0)}")
            
            # Wait before next cycle (in real scenario, this might be hours)
            if cycle < monitoring_cycles:
                print("⏳ Waiting for next cycle...")
                time.sleep(2)  # Short delay for demo
        
        except Exception as e:
            print(f"❌ Cycle {cycle} failed: {str(e)}")
    
    print("\n✅ Monitoring workflow completed!")

def example_integration_patterns():
    """Example 5: Integration patterns for different use cases"""
    
    print("\n🔗 Example 5: Integration Patterns")
    print("=" * 50)
    
    # Pattern 1: Webhook integration
    print("1. Webhook Integration Pattern:")
    print("   - Set up webhook endpoint to receive supply chain alerts")
    print("   - Configure EventBridge rules for automated triggers")
    print("   - Example: Trigger analysis when weather alerts are received")
    
    # Pattern 2: Scheduled analysis
    print("\n2. Scheduled Analysis Pattern:")
    print("   - Use EventBridge scheduled rules (every 4 hours)")
    print("   - Store results in S3 for historical analysis")
    print("   - Send alerts via SNS for critical issues")
    
    # Pattern 3: Real-time integration
    print("\n3. Real-time Integration Pattern:")
    print("   - Connect to ERP systems via API Gateway")
    print("   - Use Lambda for real-time data processing")
    print("   - Implement circuit breakers for external API failures")
    
    # Pattern 4: Batch processing
    print("\n4. Batch Processing Pattern:")
    print("   - Process large datasets using S3 and Lambda")
    print("   - Use Step Functions for complex workflows")
    print("   - Generate daily/weekly supply chain reports")

def main():
    """Run all examples"""
    
    print("🚀 Supply Chain Intelligence Agent - API Usage Examples")
    print("=" * 60)
    print("Note: Replace 'your-api-gateway-url' with your actual API endpoint")
    print("=" * 60)
    
    # Run examples
    example_basic_analysis()
    example_detailed_analysis()
    example_action_execution()
    example_monitoring_workflow()
    example_integration_patterns()
    
    print("\n🎉 All examples completed!")
    print("\n💡 Next Steps:")
    print("1. Deploy the agent using scripts/deploy.py")
    print("2. Replace the API endpoint URLs with your actual endpoints")
    print("3. Configure API keys for external services")
    print("4. Set up monitoring and alerting")
    print("5. Integrate with your existing ERP/procurement systems")

if __name__ == '__main__':
    main()