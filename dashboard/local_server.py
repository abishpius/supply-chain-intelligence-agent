#!/usr/bin/env python3
"""
Local Development Server for Supply Chain Intelligence Dashboard
Runs the dashboard locally with mock data for development and testing
"""

import os
import sys
import json
import threading
import time
from datetime import datetime, timedelta
from pathlib import Path
from http.server import HTTPServer, SimpleHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import socketserver

# Add src to path for local testing
sys.path.append(str(Path(__file__).parent.parent / 'src'))

from agent.supply_chain_agent import SupplyChainAgent

class DashboardAPIHandler(SimpleHTTPRequestHandler):
    """Custom handler for dashboard API endpoints"""
    
    def __init__(self, *args, **kwargs):
        self.agent = SupplyChainAgent()
        super().__init__(*args, **kwargs)
    
    def do_GET(self):
        """Handle GET requests"""
        
        parsed_path = urlparse(self.path)
        path = parsed_path.path
        query_params = parse_qs(parsed_path.query)
        
        # API endpoints
        if path.startswith('/api/'):
            self.handle_api_request(path, query_params)
        else:
            # Serve static files
            self.serve_static_files(path)
    
    def do_POST(self):
        """Handle POST requests"""
        
        parsed_path = urlparse(self.path)
        path = parsed_path.path
        
        if path.startswith('/api/'):
            # Read POST data
            content_length = int(self.headers.get('Content-Length', 0))
            post_data = self.rfile.read(content_length)
            
            try:
                post_json = json.loads(post_data.decode('utf-8')) if post_data else {}
            except json.JSONDecodeError:
                post_json = {}
            
            self.handle_api_request(path, post_json)
        else:
            self.send_error(404, "Not Found")
    
    def handle_api_request(self, path, params):
        """Handle API requests"""
        
        try:
            if path == '/api/dashboard/data':
                data = self.get_dashboard_data(params)
            elif path == '/api/dashboard/suppliers':
                data = self.get_supplier_data()
            elif path == '/api/dashboard/locations':
                data = self.get_location_data()
            elif path == '/api/dashboard/health':
                data = self.get_health_data()
            elif path == '/api/supply-chain':
                data = self.get_supply_chain_analysis(params)
            else:
                self.send_error(404, "API endpoint not found")
                return
            
            # Send JSON response
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
            self.send_header('Access-Control-Allow-Headers', 'Content-Type')
            self.end_headers()
            
            response_json = json.dumps(data, indent=2)
            self.wfile.write(response_json.encode('utf-8'))
            
        except Exception as e:
            print(f"API Error: {str(e)}")
            self.send_error(500, f"Internal Server Error: {str(e)}")
    
    def serve_static_files(self, path):
        """Serve static dashboard files"""
        
        dashboard_dir = Path(__file__).parent / 'frontend'
        
        # Default to index.html
        if path == '/' or path == '':
            path = '/index.html'
        
        file_path = dashboard_dir / path.lstrip('/')
        
        if file_path.exists() and file_path.is_file():
            # Determine content type
            content_types = {
                '.html': 'text/html',
                '.css': 'text/css',
                '.js': 'application/javascript',
                '.json': 'application/json',
                '.png': 'image/png',
                '.jpg': 'image/jpeg',
                '.jpeg': 'image/jpeg',
                '.gif': 'image/gif',
                '.svg': 'image/svg+xml'
            }
            
            content_type = content_types.get(file_path.suffix, 'text/plain')
            
            self.send_response(200)
            self.send_header('Content-Type', content_type)
            self.send_header('Cache-Control', 'no-cache')
            self.end_headers()
            
            with open(file_path, 'rb') as f:
                self.wfile.write(f.read())
        else:
            # For SPA routing, serve index.html for unknown paths
            if not path.startswith('/api/'):
                index_path = dashboard_dir / 'index.html'
                if index_path.exists():
                    self.send_response(200)
                    self.send_header('Content-Type', 'text/html')
                    self.send_header('Cache-Control', 'no-cache')
                    self.end_headers()
                    
                    with open(index_path, 'rb') as f:
                        self.wfile.write(f.read())
                else:
                    self.send_error(404, "File not found")
            else:
                self.send_error(404, "File not found")
    
    def get_dashboard_data(self, params):
        """Get comprehensive dashboard data"""
        
        try:
            # Get current analysis using the agent
            context = {
                'locations': ['Shanghai', 'Rotterdam', 'Los Angeles', 'Hamburg', 'Singapore'],
                'inventory': self.get_sample_inventory(),
                'demand_forecast': self.get_sample_demand_forecast()
            }
            
            current_analysis = self.agent.analyze_supply_chain_risks(context)
            
            # Add mock historical data and other dashboard-specific data
            dashboard_data = {
                'current_analysis': current_analysis,
                'historical_risk_data': self.get_mock_historical_data(),
                'recent_actions': self.get_mock_recent_actions(),
                'performance_metrics': self.get_mock_performance_metrics(),
                'alerts': self.get_mock_alerts(),
                'timestamp': datetime.utcnow().isoformat(),
                'local_mode': True
            }
            
            return dashboard_data
            
        except Exception as e:
            print(f"Error getting dashboard data: {str(e)}")
            return self.get_fallback_data()
    
    def get_supply_chain_analysis(self, params):
        """Get supply chain analysis (for API compatibility)"""
        
        try:
            context = {
                'locations': params.get('locations', ['Shanghai', 'Rotterdam', 'Los Angeles']),
                'inventory': params.get('current_inventory', {}),
                'demand_forecast': params.get('demand_forecast', {})
            }
            
            analysis_results = self.agent.analyze_supply_chain_risks(context)
            
            return {
                'analysis_results': analysis_results,
                'request_id': 'local_' + str(int(time.time())),
                'timestamp': datetime.utcnow().isoformat()
            }
            
        except Exception as e:
            print(f"Error in supply chain analysis: {str(e)}")
            return {'error': str(e)}
    
    def get_supplier_data(self):
        """Get supplier performance data"""
        
        try:
            from agent.services.supplier_service import SupplierService
            supplier_service = SupplierService()
            
            performance_data = supplier_service.get_supplier_performance_metrics()
            
            # Format for dashboard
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
            print(f"Error getting supplier data: {str(e)}")
            return {'suppliers': [], 'summary': {}}
    
    def get_location_data(self):
        """Get location status data"""
        
        locations = {
            'Shanghai': {'status': 'warning', 'issues': ['Port congestion', 'Weather alerts']},
            'Rotterdam': {'status': 'operational', 'issues': []},
            'Los Angeles': {'status': 'operational', 'issues': []},
            'Hamburg': {'status': 'critical', 'issues': ['Strike action', 'Capacity constraints']},
            'Singapore': {'status': 'operational', 'issues': []},
            'Mumbai': {'status': 'warning', 'issues': ['Monsoon delays']},
            'Tokyo': {'status': 'operational', 'issues': []}
        }
        
        for location in locations:
            locations[location]['last_updated'] = datetime.utcnow().isoformat()
            locations[location]['suppliers_count'] = 2  # Mock data
        
        return locations
    
    def get_health_data(self):
        """Get system health data"""
        
        return {
            'status': 'healthy',
            'timestamp': datetime.utcnow().isoformat(),
            'version': '1.0.0',
            'mode': 'local_development',
            'services': {
                'agent': 'operational',
                'weather_service': 'operational',
                'market_service': 'operational',
                'supplier_service': 'operational',
                'news_service': 'operational'
            }
        }
    
    def get_sample_inventory(self):
        """Get sample inventory data"""
        
        return {
            'electronics_components': {
                'microprocessors': {'stock': 1500, 'reorder_point': 500},
                'memory_modules': {'stock': 3000, 'reorder_point': 1000},
                'sensors': {'stock': 800, 'reorder_point': 300}
            },
            'raw_materials': {
                'steel': {'stock': 50000, 'unit': 'kg', 'reorder_point': 15000},
                'aluminum': {'stock': 25000, 'unit': 'kg', 'reorder_point': 8000},
                'copper': {'stock': 12000, 'unit': 'kg', 'reorder_point': 4000}
            }
        }
    
    def get_sample_demand_forecast(self):
        """Get sample demand forecast"""
        
        return {
            'next_30_days': {
                'electronics_components': 2000,
                'raw_materials': 35000
            },
            'next_90_days': {
                'electronics_components': 7500,
                'raw_materials': 120000
            }
        }
    
    def get_mock_historical_data(self):
        """Get mock historical risk data"""
        
        return {
            'overall': [2.1, 2.3, 1.8, 2.5, 2.2, 1.9, 2.4],
            'weather': [1.2, 1.8, 1.1, 2.1, 1.5, 1.0, 1.7],
            'supplier': [2.0, 2.1, 2.3, 2.0, 2.4, 2.2, 2.1],
            'market': [2.5, 2.2, 2.0, 2.8, 2.3, 2.1, 2.6],
            'dates': [(datetime.utcnow() - timedelta(days=i)).strftime('%Y-%m-%d') for i in range(6, -1, -1)]
        }
    
    def get_mock_recent_actions(self):
        """Get mock recent actions"""
        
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
    
    def get_mock_performance_metrics(self):
        """Get mock performance metrics"""
        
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
    
    def get_mock_alerts(self):
        """Get mock alerts"""
        
        return [
            {
                'id': 'alert_weather',
                'type': 'warning',
                'title': 'Weather Alert: Port Congestion',
                'message': 'Shanghai port experiencing delays due to typhoon',
                'timestamp': datetime.utcnow().isoformat()
            },
            {
                'id': 'alert_supplier',
                'type': 'info',
                'title': 'Supplier Performance Update',
                'message': 'Pacific Logistics Partners performance improved',
                'timestamp': (datetime.utcnow() - timedelta(hours=1)).isoformat()
            }
        ]
    
    def get_fallback_data(self):
        """Fallback data when agent fails"""
        
        return {
            'current_analysis': {
                'overall_risk_level': 'Medium',
                'weather_risks': {'overall_risk_level': 'Low'},
                'supplier_performance': {'overall_supply_health': 'Good'},
                'market_conditions': {'supply_chain_impact': 'Medium'}
            },
            'historical_risk_data': self.get_mock_historical_data(),
            'recent_actions': [],
            'performance_metrics': {},
            'alerts': [],
            'timestamp': datetime.utcnow().isoformat(),
            'fallback_mode': True
        }
    
    def do_OPTIONS(self):
        """Handle CORS preflight requests"""
        
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
    
    def log_message(self, format, *args):
        """Custom log message format"""
        
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        print(f"[{timestamp}] {format % args}")

def create_local_config():
    """Create local configuration file"""
    
    config_js = """
// Local development configuration
window.SUPPLY_CHAIN_API_ENDPOINT = 'http://localhost:8000/api/dashboard/data';
window.DASHBOARD_CONFIG = {
    apiEndpoint: 'http://localhost:8000/api/dashboard',
    dataEndpoint: 'http://localhost:8000/api/dashboard/data',
    suppliersEndpoint: 'http://localhost:8000/api/dashboard/suppliers',
    locationsEndpoint: 'http://localhost:8000/api/dashboard/locations',
    healthEndpoint: 'http://localhost:8000/api/dashboard/health',
    supplyChainEndpoint: 'http://localhost:8000/api/supply-chain',
    version: '1.0.0-local',
    refreshInterval: 30000, // 30 seconds for local development
    autoRefresh: true,
    localMode: true
};

console.log('Dashboard running in LOCAL DEVELOPMENT mode');
console.log('API endpoints configured for localhost:8000');
"""
    
    config_path = Path(__file__).parent / 'frontend' / 'config.js'
    with open(config_path, 'w') as f:
        f.write(config_js)
    
    return config_path

def main():
    """Main function to start the local server"""
    
    print("🚀 Starting Supply Chain Intelligence Dashboard - Local Development Server")
    print("=" * 80)
    
    # Create local configuration
    config_path = create_local_config()
    print(f"✅ Created local configuration: {config_path}")
    
    # Set up server
    port = 8000
    handler = DashboardAPIHandler
    
    # Change to dashboard frontend directory
    dashboard_dir = Path(__file__).parent / 'frontend'
    os.chdir(dashboard_dir)
    
    try:
        with socketserver.TCPServer(("", port), handler) as httpd:
            print(f"\n🌐 Dashboard server running at: http://localhost:{port}")
            print(f"📊 Dashboard URL: http://localhost:{port}")
            print(f"🔧 API Base URL: http://localhost:{port}/api")
            print("\n📋 Available API Endpoints:")
            print(f"   • http://localhost:{port}/api/dashboard/data")
            print(f"   • http://localhost:{port}/api/dashboard/suppliers")
            print(f"   • http://localhost:{port}/api/dashboard/locations")
            print(f"   • http://localhost:{port}/api/dashboard/health")
            print(f"   • http://localhost:{port}/api/supply-chain")
            
            print(f"\n💡 Features:")
            print("   • Real-time supply chain analysis")
            print("   • Interactive dashboard with charts")
            print("   • Mock data for development")
            print("   • Auto-refresh every 30 seconds")
            print("   • CORS enabled for local development")
            
            print(f"\n🛑 Press Ctrl+C to stop the server")
            print("=" * 80)
            
            httpd.serve_forever()
            
    except KeyboardInterrupt:
        print("\n\n🛑 Server stopped by user")
    except OSError as e:
        if e.errno == 48:  # Address already in use
            print(f"\n❌ Port {port} is already in use. Try a different port or stop the existing server.")
        else:
            print(f"\n❌ Server error: {str(e)}")
    finally:
        # Clean up config file
        if config_path.exists():
            config_path.unlink()
            print("🧹 Cleaned up local configuration")

if __name__ == '__main__':
    main()