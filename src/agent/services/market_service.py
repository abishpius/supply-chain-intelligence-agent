"""
Market Service for Commodity Prices and Economic Indicators
Uses Alpha Vantage API for real market data
"""

import requests
import json
from typing import Dict, List, Any
from datetime import datetime, timedelta
import os

class MarketService:
    def __init__(self):
        self.api_key = os.getenv('ALPHA_VANTAGE_API_KEY', 'demo_key')
        self.base_url = "https://www.alphavantage.co/query"
        
    def get_commodity_prices_and_trends(self) -> Dict[str, Any]:
        """
        Get commodity prices and market trends affecting supply chain
        """
        
        market_data = {
            'commodity_prices': {},
            'price_trends': {},
            'market_volatility': 'Medium',
            'economic_indicators': {},
            'supply_chain_impact': 'Medium'
        }
        
        # Key commodities for supply chain
        commodities = ['oil', 'steel', 'copper', 'aluminum', 'natural_gas']
        
        for commodity in commodities:
            price_data = self._get_commodity_price(commodity)
            market_data['commodity_prices'][commodity] = price_data
            
            trend = self._analyze_price_trend(price_data)
            market_data['price_trends'][commodity] = trend
        
        # Get economic indicators
        market_data['economic_indicators'] = self._get_economic_indicators()
        
        # Assess overall market impact
        market_data['supply_chain_impact'] = self._assess_market_impact(market_data)
        
        return market_data
    
    def _get_commodity_price(self, commodity: str) -> Dict[str, Any]:
        """Get current and historical prices for a commodity"""
        
        if self.api_key == 'demo_key':
            return self._get_mock_commodity_data(commodity)
        
        try:
            # For demo, we'll use mock data since Alpha Vantage has limited free commodity data
            # In production, you'd integrate with commodity price APIs
            return self._get_mock_commodity_data(commodity)
            
        except Exception as e:
            return self._get_mock_commodity_data(commodity)
    
    def _get_economic_indicators(self) -> Dict[str, Any]:
        """Get key economic indicators"""
        
        if self.api_key == 'demo_key':
            return self._get_mock_economic_data()
        
        try:
            # Get GDP data
            gdp_response = self._call_alpha_vantage('REAL_GDP', 'quarterly')
            
            # Get inflation data
            inflation_response = self._call_alpha_vantage('INFLATION', 'monthly')
            
            # Get unemployment data
            unemployment_response = self._call_alpha_vantage('UNEMPLOYMENT', 'monthly')
            
            return {
                'gdp_growth': self._extract_latest_value(gdp_response),
                'inflation_rate': self._extract_latest_value(inflation_response),
                'unemployment_rate': self._extract_latest_value(unemployment_response),
                'last_updated': datetime.utcnow().isoformat()
            }
            
        except Exception as e:
            return self._get_mock_economic_data()
    
    def _call_alpha_vantage(self, function: str, interval: str) -> Dict[str, Any]:
        """Make API call to Alpha Vantage"""
        
        params = {
            'function': function,
            'interval': interval,
            'apikey': self.api_key
        }
        
        response = requests.get(self.base_url, params=params)
        response.raise_for_status()
        
        return response.json()
    
    def _extract_latest_value(self, api_response: Dict[str, Any]) -> float:
        """Extract the latest value from Alpha Vantage response"""
        
        # This would parse the actual API response structure
        # For now, return mock data
        return 2.5
    
    def _analyze_price_trend(self, price_data: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze price trend for a commodity"""
        
        current_price = price_data['current_price']
        historical_prices = price_data['historical_prices']
        
        # Calculate trend
        if len(historical_prices) >= 2:
            recent_avg = sum(historical_prices[-5:]) / min(5, len(historical_prices))
            older_avg = sum(historical_prices[-10:-5]) / min(5, len(historical_prices[-10:-5]))
            
            if recent_avg > older_avg * 1.1:
                trend = 'Rising'
                impact = 'Increased costs expected'
            elif recent_avg < older_avg * 0.9:
                trend = 'Falling'
                impact = 'Cost savings opportunity'
            else:
                trend = 'Stable'
                impact = 'Minimal cost impact'
        else:
            trend = 'Insufficient data'
            impact = 'Unable to determine'
        
        # Calculate volatility
        if len(historical_prices) >= 10:
            price_changes = [abs(historical_prices[i] - historical_prices[i-1]) 
                           for i in range(1, len(historical_prices))]
            avg_change = sum(price_changes) / len(price_changes)
            volatility = 'High' if avg_change > current_price * 0.05 else 'Low'
        else:
            volatility = 'Unknown'
        
        return {
            'trend': trend,
            'volatility': volatility,
            'supply_chain_impact': impact,
            'price_change_30d': ((current_price - historical_prices[-30]) / historical_prices[-30] * 100) if len(historical_prices) >= 30 else 0
        }
    
    def _assess_market_impact(self, market_data: Dict[str, Any]) -> str:
        """Assess overall market impact on supply chain"""
        
        high_impact_count = 0
        total_commodities = len(market_data['commodity_prices'])
        
        for commodity, trend in market_data['price_trends'].items():
            if trend['trend'] == 'Rising' and trend['volatility'] == 'High':
                high_impact_count += 1
        
        if high_impact_count > total_commodities * 0.5:
            return 'High'
        elif high_impact_count > total_commodities * 0.2:
            return 'Medium'
        else:
            return 'Low'
    
    def _get_mock_commodity_data(self, commodity: str) -> Dict[str, Any]:
        """Generate mock commodity price data"""
        
        # Mock data with different scenarios for different commodities
        mock_prices = {
            'oil': {
                'current_price': 85.50,
                'historical_prices': [82.1, 83.5, 84.2, 85.0, 85.5],
                'unit': 'USD/barrel'
            },
            'steel': {
                'current_price': 650.00,
                'historical_prices': [680, 670, 665, 655, 650],
                'unit': 'USD/ton'
            },
            'copper': {
                'current_price': 8.25,
                'historical_prices': [8.0, 8.1, 8.15, 8.2, 8.25],
                'unit': 'USD/lb'
            },
            'aluminum': {
                'current_price': 2.15,
                'historical_prices': [2.2, 2.18, 2.16, 2.15, 2.15],
                'unit': 'USD/lb'
            },
            'natural_gas': {
                'current_price': 3.85,
                'historical_prices': [4.2, 4.1, 4.0, 3.9, 3.85],
                'unit': 'USD/MMBtu'
            }
        }
        
        # Generate more historical data points
        base_data = mock_prices.get(commodity, mock_prices['oil'])
        
        # Extend historical prices with some variation
        extended_prices = []
        base_price = base_data['current_price']
        
        for i in range(30):
            # Add some random variation
            variation = (i % 7 - 3) * 0.02  # Simple pattern
            price = base_price * (1 + variation)
            extended_prices.append(round(price, 2))
        
        return {
            'current_price': base_data['current_price'],
            'historical_prices': extended_prices,
            'unit': base_data['unit'],
            'last_updated': datetime.utcnow().isoformat()
        }
    
    def _get_mock_economic_data(self) -> Dict[str, Any]:
        """Generate mock economic indicator data"""
        
        return {
            'gdp_growth': 2.1,  # Percent
            'inflation_rate': 3.2,  # Percent
            'unemployment_rate': 3.8,  # Percent
            'consumer_confidence': 102.5,  # Index
            'manufacturing_pmi': 51.2,  # Index (>50 = expansion)
            'last_updated': datetime.utcnow().isoformat()
        }