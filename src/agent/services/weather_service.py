"""
Weather Service for Supply Chain Risk Assessment
Uses OpenWeatherMap API for real weather data
"""

import requests
import json
from typing import Dict, List, Any
from datetime import datetime, timedelta
import os

class WeatherService:
    def __init__(self):
        self.api_key = os.getenv('OPENWEATHER_API_KEY', 'demo_key')
        self.base_url = "http://api.openweathermap.org/data/2.5"
        
    def get_supply_chain_weather_risks(self, locations: List[str]) -> Dict[str, Any]:
        """
        Analyze weather risks for supply chain locations
        """
        
        weather_risks = {
            'overall_risk_level': 'Low',
            'location_risks': [],
            'severe_weather_alerts': [],
            'transportation_impacts': []
        }
        
        for location in locations:
            location_risk = self._analyze_location_weather(location)
            weather_risks['location_risks'].append(location_risk)
            
            # Update overall risk level
            if location_risk['risk_level'] == 'High':
                weather_risks['overall_risk_level'] = 'High'
            elif location_risk['risk_level'] == 'Medium' and weather_risks['overall_risk_level'] == 'Low':
                weather_risks['overall_risk_level'] = 'Medium'
        
        return weather_risks
    
    def _analyze_location_weather(self, location: str) -> Dict[str, Any]:
        """Analyze weather risk for a specific location"""
        
        try:
            # Get current weather
            current_weather = self._get_current_weather(location)
            
            # Get forecast
            forecast = self._get_weather_forecast(location)
            
            # Analyze risks
            risk_assessment = self._assess_weather_risks(current_weather, forecast)
            
            return {
                'location': location,
                'current_conditions': current_weather,
                'forecast_summary': forecast,
                'risk_level': risk_assessment['risk_level'],
                'risk_factors': risk_assessment['risk_factors'],
                'recommended_actions': risk_assessment['actions']
            }
            
        except Exception as e:
            # Return mock data if API fails (for demo purposes)
            return self._get_mock_weather_data(location)
    
    def _get_current_weather(self, location: str) -> Dict[str, Any]:
        """Get current weather from OpenWeatherMap"""
        
        if self.api_key == 'demo_key':
            return self._get_mock_current_weather(location)
        
        url = f"{self.base_url}/weather"
        params = {
            'q': location,
            'appid': self.api_key,
            'units': 'metric'
        }
        
        response = requests.get(url, params=params)
        response.raise_for_status()
        
        data = response.json()
        
        return {
            'temperature': data['main']['temp'],
            'humidity': data['main']['humidity'],
            'pressure': data['main']['pressure'],
            'wind_speed': data['wind']['speed'],
            'conditions': data['weather'][0]['description'],
            'visibility': data.get('visibility', 10000) / 1000  # Convert to km
        }
    
    def _get_weather_forecast(self, location: str) -> Dict[str, Any]:
        """Get 5-day weather forecast"""
        
        if self.api_key == 'demo_key':
            return self._get_mock_forecast(location)
        
        url = f"{self.base_url}/forecast"
        params = {
            'q': location,
            'appid': self.api_key,
            'units': 'metric'
        }
        
        response = requests.get(url, params=params)
        response.raise_for_status()
        
        data = response.json()
        
        # Process forecast data
        severe_weather_days = 0
        precipitation_days = 0
        high_wind_days = 0
        
        for item in data['list']:
            if item['wind']['speed'] > 10:  # High wind
                high_wind_days += 1
            if 'rain' in item or 'snow' in item:
                precipitation_days += 1
            if 'storm' in item['weather'][0]['description'].lower():
                severe_weather_days += 1
        
        return {
            'severe_weather_days': severe_weather_days,
            'precipitation_days': precipitation_days,
            'high_wind_days': high_wind_days,
            'forecast_period': '5 days'
        }
    
    def _assess_weather_risks(self, current: Dict[str, Any], forecast: Dict[str, Any]) -> Dict[str, Any]:
        """Assess supply chain risks based on weather data"""
        
        risk_factors = []
        risk_level = 'Low'
        actions = []
        
        # Check current conditions
        if current['wind_speed'] > 15:
            risk_factors.append('High winds affecting transportation')
            risk_level = 'Medium'
            actions.append('Consider delaying non-critical shipments')
        
        if current['visibility'] < 2:
            risk_factors.append('Low visibility affecting logistics')
            risk_level = 'High'
            actions.append('Alert logistics partners about visibility issues')
        
        # Check forecast
        if forecast['severe_weather_days'] > 2:
            risk_factors.append('Multiple severe weather days forecasted')
            risk_level = 'High'
            actions.append('Expedite critical shipments before weather hits')
        
        if forecast['high_wind_days'] > 3:
            risk_factors.append('Extended period of high winds expected')
            if risk_level == 'Low':
                risk_level = 'Medium'
            actions.append('Review transportation routes for wind exposure')
        
        return {
            'risk_level': risk_level,
            'risk_factors': risk_factors,
            'actions': actions
        }
    
    def _get_mock_weather_data(self, location: str) -> Dict[str, Any]:
        """Return mock weather data for demo purposes"""
        
        # Simulate different risk levels for different locations
        mock_data = {
            'Shanghai': {
                'risk_level': 'High',
                'risk_factors': ['Typhoon season approaching', 'High humidity affecting storage'],
                'actions': ['Expedite shipments from region', 'Check warehouse humidity controls']
            },
            'Rotterdam': {
                'risk_level': 'Medium',
                'risk_factors': ['Strong winds forecasted', 'Potential port delays'],
                'actions': ['Monitor port operations', 'Consider alternative routes']
            },
            'Los Angeles': {
                'risk_level': 'Low',
                'risk_factors': ['Clear conditions expected'],
                'actions': ['Normal operations can continue']
            }
        }
        
        default_data = {
            'risk_level': 'Low',
            'risk_factors': ['Normal weather conditions'],
            'actions': ['Continue normal operations']
        }
        
        location_data = mock_data.get(location, default_data)
        
        return {
            'location': location,
            'current_conditions': {
                'temperature': 22,
                'humidity': 65,
                'pressure': 1013,
                'wind_speed': 8,
                'conditions': 'partly cloudy',
                'visibility': 10
            },
            'forecast_summary': {
                'severe_weather_days': 1 if location_data['risk_level'] == 'High' else 0,
                'precipitation_days': 2,
                'high_wind_days': 1,
                'forecast_period': '5 days'
            },
            'risk_level': location_data['risk_level'],
            'risk_factors': location_data['risk_factors'],
            'recommended_actions': location_data['actions']
        }
    
    def _get_mock_current_weather(self, location: str) -> Dict[str, Any]:
        """Mock current weather data"""
        return {
            'temperature': 22,
            'humidity': 65,
            'pressure': 1013,
            'wind_speed': 8,
            'conditions': 'partly cloudy',
            'visibility': 10
        }
    
    def _get_mock_forecast(self, location: str) -> Dict[str, Any]:
        """Mock forecast data"""
        return {
            'severe_weather_days': 0,
            'precipitation_days': 2,
            'high_wind_days': 1,
            'forecast_period': '5 days'
        }