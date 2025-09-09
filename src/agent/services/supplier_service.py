"""
Supplier Service for Performance Metrics and Management
Mock supplier data with extensibility for real ERP integrations
"""

import json
from typing import Dict, List, Any
from datetime import datetime, timedelta
import random

class SupplierService:
    def __init__(self):
        # In production, this would connect to ERP systems like SAP, Oracle, etc.
        self.suppliers_db = self._initialize_mock_suppliers()
        
    def get_supplier_performance_metrics(self) -> Dict[str, Any]:
        """
        Get comprehensive supplier performance metrics
        """
        
        performance_data = {
            'supplier_scores': {},
            'risk_assessments': {},
            'delivery_performance': {},
            'quality_metrics': {},
            'cost_competitiveness': {},
            'overall_supply_health': 'Good'
        }
        
        for supplier_id, supplier in self.suppliers_db.items():
            # Calculate performance scores
            performance_data['supplier_scores'][supplier_id] = self._calculate_supplier_score(supplier)
            
            # Assess risks
            performance_data['risk_assessments'][supplier_id] = self._assess_supplier_risk(supplier)
            
            # Delivery metrics
            performance_data['delivery_performance'][supplier_id] = self._get_delivery_metrics(supplier)
            
            # Quality metrics
            performance_data['quality_metrics'][supplier_id] = self._get_quality_metrics(supplier)
            
            # Cost analysis
            performance_data['cost_competitiveness'][supplier_id] = self._analyze_cost_competitiveness(supplier)
        
        # Assess overall supply chain health
        performance_data['overall_supply_health'] = self._assess_overall_health(performance_data)
        
        return performance_data
    
    def _initialize_mock_suppliers(self) -> Dict[str, Dict[str, Any]]:
        """Initialize mock supplier database"""
        
        suppliers = {
            'SUPP001': {
                'name': 'Global Manufacturing Corp',
                'location': 'Shanghai, China',
                'category': 'Electronics Components',
                'contract_value': 2500000,
                'relationship_years': 5,
                'recent_deliveries': [
                    {'date': '2024-01-15', 'on_time': True, 'quality_score': 95, 'quantity_accuracy': 100},
                    {'date': '2024-01-10', 'on_time': True, 'quality_score': 92, 'quantity_accuracy': 98},
                    {'date': '2024-01-05', 'on_time': False, 'quality_score': 88, 'quantity_accuracy': 100},
                    {'date': '2023-12-28', 'on_time': True, 'quality_score': 94, 'quantity_accuracy': 100},
                    {'date': '2023-12-20', 'on_time': True, 'quality_score': 96, 'quantity_accuracy': 100}
                ],
                'financial_health': 'Stable',
                'certifications': ['ISO9001', 'ISO14001'],
                'backup_suppliers': ['SUPP004', 'SUPP007']
            },
            'SUPP002': {
                'name': 'European Steel Solutions',
                'location': 'Rotterdam, Netherlands',
                'category': 'Raw Materials',
                'contract_value': 1800000,
                'relationship_years': 8,
                'recent_deliveries': [
                    {'date': '2024-01-12', 'on_time': True, 'quality_score': 98, 'quantity_accuracy': 100},
                    {'date': '2024-01-08', 'on_time': True, 'quality_score': 97, 'quantity_accuracy': 100},
                    {'date': '2024-01-03', 'on_time': True, 'quality_score': 99, 'quantity_accuracy': 100},
                    {'date': '2023-12-25', 'on_time': False, 'quality_score': 95, 'quantity_accuracy': 98},
                    {'date': '2023-12-18', 'on_time': True, 'quality_score': 98, 'quantity_accuracy': 100}
                ],
                'financial_health': 'Strong',
                'certifications': ['ISO9001', 'ISO45001'],
                'backup_suppliers': ['SUPP005', 'SUPP008']
            },
            'SUPP003': {
                'name': 'Pacific Logistics Partners',
                'location': 'Los Angeles, USA',
                'category': 'Packaging Materials',
                'contract_value': 950000,
                'relationship_years': 3,
                'recent_deliveries': [
                    {'date': '2024-01-14', 'on_time': False, 'quality_score': 85, 'quantity_accuracy': 95},
                    {'date': '2024-01-09', 'on_time': False, 'quality_score': 87, 'quantity_accuracy': 97},
                    {'date': '2024-01-04', 'on_time': True, 'quality_score': 89, 'quantity_accuracy': 100},
                    {'date': '2023-12-27', 'on_time': False, 'quality_score': 84, 'quantity_accuracy': 93},
                    {'date': '2023-12-19', 'on_time': True, 'quality_score': 91, 'quantity_accuracy': 100}
                ],
                'financial_health': 'Concerning',
                'certifications': ['ISO9001'],
                'backup_suppliers': ['SUPP006', 'SUPP009']
            }
        }
        
        return suppliers
    
    def _calculate_supplier_score(self, supplier: Dict[str, Any]) -> Dict[str, Any]:
        """Calculate overall supplier performance score"""
        
        deliveries = supplier['recent_deliveries']
        
        # On-time delivery rate
        on_time_rate = sum(1 for d in deliveries if d['on_time']) / len(deliveries) * 100
        
        # Average quality score
        avg_quality = sum(d['quality_score'] for d in deliveries) / len(deliveries)
        
        # Quantity accuracy
        avg_quantity_accuracy = sum(d['quantity_accuracy'] for d in deliveries) / len(deliveries)
        
        # Financial health score
        financial_scores = {'Strong': 100, 'Stable': 80, 'Concerning': 50, 'Poor': 20}
        financial_score = financial_scores.get(supplier['financial_health'], 60)
        
        # Relationship stability (years of partnership)
        relationship_score = min(supplier['relationship_years'] * 10, 100)
        
        # Weighted overall score
        overall_score = (
            on_time_rate * 0.3 +
            avg_quality * 0.25 +
            avg_quantity_accuracy * 0.2 +
            financial_score * 0.15 +
            relationship_score * 0.1
        )
        
        return {
            'overall_score': round(overall_score, 1),
            'on_time_delivery_rate': round(on_time_rate, 1),
            'average_quality_score': round(avg_quality, 1),
            'quantity_accuracy_rate': round(avg_quantity_accuracy, 1),
            'financial_health_score': financial_score,
            'relationship_stability_score': relationship_score,
            'grade': self._score_to_grade(overall_score)
        }
    
    def _assess_supplier_risk(self, supplier: Dict[str, Any]) -> Dict[str, Any]:
        """Assess various risk factors for a supplier"""
        
        risk_factors = []
        risk_level = 'Low'
        
        # Financial risk
        if supplier['financial_health'] in ['Concerning', 'Poor']:
            risk_factors.append('Financial instability')
            risk_level = 'High' if supplier['financial_health'] == 'Poor' else 'Medium'
        
        # Geographic risk (simplified)
        high_risk_locations = ['Shanghai', 'Mumbai', 'Istanbul']
        if any(location in supplier['location'] for location in high_risk_locations):
            risk_factors.append('Geographic/political risk')
            if risk_level == 'Low':
                risk_level = 'Medium'
        
        # Performance risk
        deliveries = supplier['recent_deliveries']
        on_time_rate = sum(1 for d in deliveries if d['on_time']) / len(deliveries)
        if on_time_rate < 0.8:
            risk_factors.append('Poor delivery performance')
            risk_level = 'High'
        
        # Quality risk
        avg_quality = sum(d['quality_score'] for d in deliveries) / len(deliveries)
        if avg_quality < 90:
            risk_factors.append('Quality concerns')
            if risk_level == 'Low':
                risk_level = 'Medium'
        
        # Concentration risk
        if supplier['contract_value'] > 2000000:
            risk_factors.append('High dependency - large contract value')
            if risk_level == 'Low':
                risk_level = 'Medium'
        
        return {
            'risk_level': risk_level,
            'risk_factors': risk_factors,
            'mitigation_strategies': self._get_mitigation_strategies(risk_factors),
            'backup_suppliers_available': len(supplier.get('backup_suppliers', [])) > 0
        }
    
    def _get_delivery_metrics(self, supplier: Dict[str, Any]) -> Dict[str, Any]:
        """Get detailed delivery performance metrics"""
        
        deliveries = supplier['recent_deliveries']
        
        on_time_deliveries = [d for d in deliveries if d['on_time']]
        late_deliveries = [d for d in deliveries if not d['on_time']]
        
        return {
            'total_deliveries': len(deliveries),
            'on_time_deliveries': len(on_time_deliveries),
            'late_deliveries': len(late_deliveries),
            'on_time_percentage': round(len(on_time_deliveries) / len(deliveries) * 100, 1),
            'average_delay_days': 2.5 if late_deliveries else 0,  # Mock calculation
            'delivery_trend': 'Improving' if len(deliveries) >= 3 and deliveries[-1]['on_time'] else 'Stable'
        }
    
    def _get_quality_metrics(self, supplier: Dict[str, Any]) -> Dict[str, Any]:
        """Get quality performance metrics"""
        
        deliveries = supplier['recent_deliveries']
        quality_scores = [d['quality_score'] for d in deliveries]
        
        return {
            'average_quality_score': round(sum(quality_scores) / len(quality_scores), 1),
            'quality_trend': 'Stable',  # Simplified
            'defect_rate': round((100 - sum(quality_scores) / len(quality_scores)) / 10, 2),
            'quality_certifications': supplier.get('certifications', []),
            'recent_quality_issues': len([q for q in quality_scores if q < 90])
        }
    
    def _analyze_cost_competitiveness(self, supplier: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze cost competitiveness"""
        
        # Mock cost analysis - in production this would compare with market rates
        base_competitiveness = random.uniform(85, 115)  # Percentage of market rate
        
        return {
            'cost_competitiveness_index': round(base_competitiveness, 1),
            'market_position': 'Competitive' if base_competitiveness < 105 else 'Above Market',
            'cost_trend': 'Stable',
            'potential_savings': max(0, round((base_competitiveness - 100) * supplier['contract_value'] / 100, 0)),
            'contract_value': supplier['contract_value']
        }
    
    def _assess_overall_health(self, performance_data: Dict[str, Any]) -> str:
        """Assess overall supply chain health"""
        
        high_risk_suppliers = 0
        total_suppliers = len(performance_data['supplier_scores'])
        
        for supplier_id, risk_data in performance_data['risk_assessments'].items():
            if risk_data['risk_level'] == 'High':
                high_risk_suppliers += 1
        
        if high_risk_suppliers > total_suppliers * 0.3:
            return 'Poor'
        elif high_risk_suppliers > 0:
            return 'Concerning'
        else:
            return 'Good'
    
    def _score_to_grade(self, score: float) -> str:
        """Convert numerical score to letter grade"""
        if score >= 90:
            return 'A'
        elif score >= 80:
            return 'B'
        elif score >= 70:
            return 'C'
        elif score >= 60:
            return 'D'
        else:
            return 'F'
    
    def _get_mitigation_strategies(self, risk_factors: List[str]) -> List[str]:
        """Get mitigation strategies for identified risks"""
        
        strategies = []
        
        if 'Financial instability' in risk_factors:
            strategies.append('Implement more frequent financial health checks')
            strategies.append('Consider requiring financial guarantees')
        
        if 'Geographic/political risk' in risk_factors:
            strategies.append('Diversify supplier base across regions')
            strategies.append('Increase safety stock for this supplier')
        
        if 'Poor delivery performance' in risk_factors:
            strategies.append('Implement delivery performance penalties')
            strategies.append('Work with supplier on process improvements')
        
        if 'Quality concerns' in risk_factors:
            strategies.append('Increase quality inspections')
            strategies.append('Provide quality improvement support')
        
        if 'High dependency - large contract value' in risk_factors:
            strategies.append('Develop alternative suppliers')
            strategies.append('Consider splitting contract across multiple suppliers')
        
        return strategies
    
    def get_supplier_alternatives(self, primary_supplier_id: str, category: str) -> List[Dict[str, Any]]:
        """Get alternative suppliers for a given category"""
        
        # Mock alternative suppliers
        alternatives = [
            {
                'supplier_id': 'ALT001',
                'name': 'Alternative Electronics Ltd',
                'location': 'Taiwan',
                'estimated_cost_difference': '+5%',
                'lead_time': '14 days',
                'quality_rating': 'A',
                'capacity': 'High'
            },
            {
                'supplier_id': 'ALT002',
                'name': 'Backup Components Inc',
                'location': 'South Korea',
                'estimated_cost_difference': '+12%',
                'lead_time': '10 days',
                'quality_rating': 'B+',
                'capacity': 'Medium'
            }
        ]
        
        return alternatives