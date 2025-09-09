"""
News Service for Supply Chain Sentiment Analysis
Uses News API for real supply chain news and sentiment
"""

import requests
import json
from typing import Dict, List, Any
from datetime import datetime, timedelta
import os
import re

class NewsService:
    def __init__(self):
        self.api_key = os.getenv('NEWS_API_KEY', 'demo_key')
        self.base_url = "https://newsapi.org/v2"
        
    def get_supply_chain_sentiment(self) -> Dict[str, Any]:
        """
        Analyze supply chain news sentiment and identify potential disruptions
        """
        
        sentiment_data = {
            'overall_sentiment': 'Neutral',
            'sentiment_score': 0.0,  # -1 to 1 scale
            'key_topics': [],
            'disruption_alerts': [],
            'regional_impacts': {},
            'trending_issues': []
        }
        
        try:
            # Get supply chain related news
            news_articles = self._get_supply_chain_news()
            
            # Analyze sentiment
            sentiment_analysis = self._analyze_news_sentiment(news_articles)
            sentiment_data.update(sentiment_analysis)
            
            # Identify disruption patterns
            disruptions = self._identify_disruption_patterns(news_articles)
            sentiment_data['disruption_alerts'] = disruptions
            
            # Regional impact analysis
            regional_impacts = self._analyze_regional_impacts(news_articles)
            sentiment_data['regional_impacts'] = regional_impacts
            
        except Exception as e:
            # Return mock data if API fails
            sentiment_data = self._get_mock_sentiment_data()
        
        return sentiment_data
    
    def _get_supply_chain_news(self) -> List[Dict[str, Any]]:
        """Get recent supply chain related news"""
        
        if self.api_key == 'demo_key':
            return self._get_mock_news_articles()
        
        # Search for supply chain related keywords
        keywords = [
            'supply chain disruption',
            'shipping delays',
            'port congestion',
            'manufacturing shortage',
            'logistics crisis'
        ]
        
        all_articles = []
        
        for keyword in keywords:
            articles = self._search_news(keyword)
            all_articles.extend(articles)
        
        # Remove duplicates and limit results
        unique_articles = self._deduplicate_articles(all_articles)
        return unique_articles[:20]  # Limit to 20 most recent
    
    def _search_news(self, query: str) -> List[Dict[str, Any]]:
        """Search for news articles using News API"""
        
        # Calculate date range (last 7 days)
        end_date = datetime.utcnow()
        start_date = end_date - timedelta(days=7)
        
        params = {
            'q': query,
            'from': start_date.strftime('%Y-%m-%d'),
            'to': end_date.strftime('%Y-%m-%d'),
            'sortBy': 'relevancy',
            'language': 'en',
            'apiKey': self.api_key
        }
        
        response = requests.get(f"{self.base_url}/everything", params=params)
        response.raise_for_status()
        
        data = response.json()
        return data.get('articles', [])
    
    def _deduplicate_articles(self, articles: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Remove duplicate articles based on title similarity"""
        
        unique_articles = []
        seen_titles = set()
        
        for article in articles:
            title = article.get('title', '').lower()
            # Simple deduplication - in production, use more sophisticated methods
            title_key = re.sub(r'[^a-zA-Z0-9\s]', '', title)[:50]
            
            if title_key not in seen_titles:
                seen_titles.add(title_key)
                unique_articles.append(article)
        
        return unique_articles
    
    def _analyze_news_sentiment(self, articles: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Analyze sentiment of news articles"""
        
        if not articles:
            return {
                'overall_sentiment': 'Neutral',
                'sentiment_score': 0.0,
                'positive_articles': 0,
                'negative_articles': 0,
                'neutral_articles': 0
            }
        
        # Simple keyword-based sentiment analysis
        # In production, use proper NLP libraries like VADER or cloud services
        
        positive_keywords = [
            'improvement', 'recovery', 'solution', 'resolved', 'better',
            'increase', 'growth', 'expansion', 'investment', 'innovation'
        ]
        
        negative_keywords = [
            'disruption', 'delay', 'shortage', 'crisis', 'problem',
            'decline', 'decrease', 'closure', 'strike', 'conflict'
        ]
        
        sentiment_scores = []
        positive_count = 0
        negative_count = 0
        neutral_count = 0
        
        for article in articles:
            text = (article.get('title', '') + ' ' + article.get('description', '')).lower()
            
            positive_matches = sum(1 for keyword in positive_keywords if keyword in text)
            negative_matches = sum(1 for keyword in negative_keywords if keyword in text)
            
            if positive_matches > negative_matches:
                sentiment_scores.append(0.5)
                positive_count += 1
            elif negative_matches > positive_matches:
                sentiment_scores.append(-0.5)
                negative_count += 1
            else:
                sentiment_scores.append(0.0)
                neutral_count += 1
        
        avg_sentiment = sum(sentiment_scores) / len(sentiment_scores) if sentiment_scores else 0.0
        
        # Determine overall sentiment
        if avg_sentiment > 0.1:
            overall_sentiment = 'Positive'
        elif avg_sentiment < -0.1:
            overall_sentiment = 'Negative'
        else:
            overall_sentiment = 'Neutral'
        
        return {
            'overall_sentiment': overall_sentiment,
            'sentiment_score': round(avg_sentiment, 2),
            'positive_articles': positive_count,
            'negative_articles': negative_count,
            'neutral_articles': neutral_count,
            'total_articles_analyzed': len(articles)
        }
    
    def _identify_disruption_patterns(self, articles: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Identify potential supply chain disruption patterns from news"""
        
        disruption_patterns = {
            'port_congestion': ['port', 'congestion', 'shipping delay', 'container'],
            'labor_strikes': ['strike', 'labor', 'union', 'workers'],
            'natural_disasters': ['hurricane', 'earthquake', 'flood', 'typhoon', 'storm'],
            'geopolitical': ['trade war', 'sanctions', 'border', 'tariff', 'political'],
            'cyber_attacks': ['cyber', 'hack', 'ransomware', 'security breach'],
            'raw_material_shortage': ['shortage', 'scarcity', 'raw material', 'commodity']
        }
        
        identified_disruptions = []
        
        for disruption_type, keywords in disruption_patterns.items():
            matching_articles = []
            
            for article in articles:
                text = (article.get('title', '') + ' ' + article.get('description', '')).lower()
                
                if any(keyword in text for keyword in keywords):
                    matching_articles.append({
                        'title': article.get('title'),
                        'url': article.get('url'),
                        'published_at': article.get('publishedAt')
                    })
            
            if matching_articles:
                identified_disruptions.append({
                    'disruption_type': disruption_type.replace('_', ' ').title(),
                    'severity': 'High' if len(matching_articles) > 3 else 'Medium',
                    'article_count': len(matching_articles),
                    'sample_articles': matching_articles[:3],  # Top 3 articles
                    'recommended_actions': self._get_disruption_actions(disruption_type)
                })
        
        return identified_disruptions
    
    def _analyze_regional_impacts(self, articles: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Analyze regional impacts from news articles"""
        
        regions = {
            'Asia': ['china', 'japan', 'korea', 'taiwan', 'singapore', 'hong kong', 'asia'],
            'Europe': ['germany', 'netherlands', 'uk', 'france', 'italy', 'europe', 'eu'],
            'North America': ['usa', 'canada', 'mexico', 'america', 'united states'],
            'Middle East': ['suez', 'dubai', 'saudi', 'middle east', 'gulf']
        }
        
        regional_impacts = {}
        
        for region, keywords in regions.items():
            impact_articles = []
            
            for article in articles:
                text = (article.get('title', '') + ' ' + article.get('description', '')).lower()
                
                if any(keyword in text for keyword in keywords):
                    impact_articles.append(article)
            
            if impact_articles:
                regional_impacts[region] = {
                    'impact_level': 'High' if len(impact_articles) > 2 else 'Medium',
                    'article_count': len(impact_articles),
                    'key_issues': self._extract_key_issues(impact_articles)
                }
        
        return regional_impacts
    
    def _extract_key_issues(self, articles: List[Dict[str, Any]]) -> List[str]:
        """Extract key issues from articles"""
        
        # Simple keyword extraction - in production, use proper NLP
        issue_keywords = [
            'delay', 'shortage', 'disruption', 'congestion', 'strike',
            'closure', 'capacity', 'demand', 'supply', 'logistics'
        ]
        
        issues = []
        for article in articles:
            text = (article.get('title', '') + ' ' + article.get('description', '')).lower()
            
            for keyword in issue_keywords:
                if keyword in text and keyword not in issues:
                    issues.append(keyword.title())
        
        return issues[:5]  # Top 5 issues
    
    def _get_disruption_actions(self, disruption_type: str) -> List[str]:
        """Get recommended actions for different disruption types"""
        
        action_map = {
            'port_congestion': [
                'Consider alternative shipping routes',
                'Increase safety stock levels',
                'Communicate delays to customers proactively'
            ],
            'labor_strikes': [
                'Activate backup suppliers',
                'Expedite critical shipments',
                'Monitor strike duration and impact'
            ],
            'natural_disasters': [
                'Check supplier locations against affected areas',
                'Implement emergency procurement procedures',
                'Assess insurance coverage'
            ],
            'geopolitical': [
                'Review supplier geographic distribution',
                'Assess tariff impacts on costs',
                'Consider supply chain diversification'
            ],
            'cyber_attacks': [
                'Verify supplier cybersecurity status',
                'Implement additional security measures',
                'Prepare manual backup processes'
            ],
            'raw_material_shortage': [
                'Secure alternative material sources',
                'Consider material substitutions',
                'Increase raw material inventory'
            ]
        }
        
        return action_map.get(disruption_type, ['Monitor situation closely'])
    
    def _get_mock_news_articles(self) -> List[Dict[str, Any]]:
        """Generate mock news articles for demo"""
        
        mock_articles = [
            {
                'title': 'Major Port Congestion Reported in Shanghai Due to COVID-19 Restrictions',
                'description': 'Shipping delays expected to impact global supply chains as Shanghai port faces significant congestion.',
                'url': 'https://example.com/news1',
                'publishedAt': '2024-01-15T10:30:00Z',
                'source': {'name': 'Supply Chain News'}
            },
            {
                'title': 'Steel Prices Rise 15% Following Raw Material Shortages',
                'description': 'Manufacturing costs expected to increase as steel suppliers struggle with raw material availability.',
                'url': 'https://example.com/news2',
                'publishedAt': '2024-01-14T14:20:00Z',
                'source': {'name': 'Industry Today'}
            },
            {
                'title': 'New Trade Agreement Improves Supply Chain Efficiency',
                'description': 'Recent trade deal between major economies expected to reduce shipping times and costs.',
                'url': 'https://example.com/news3',
                'publishedAt': '2024-01-13T09:15:00Z',
                'source': {'name': 'Economic Times'}
            },
            {
                'title': 'Logistics Companies Invest in AI for Better Route Optimization',
                'description': 'Technology investments showing promising results in reducing delivery times and costs.',
                'url': 'https://example.com/news4',
                'publishedAt': '2024-01-12T16:45:00Z',
                'source': {'name': 'Tech Supply Chain'}
            }
        ]
        
        return mock_articles
    
    def _get_mock_sentiment_data(self) -> Dict[str, Any]:
        """Generate mock sentiment data for demo"""
        
        return {
            'overall_sentiment': 'Negative',
            'sentiment_score': -0.3,
            'positive_articles': 1,
            'negative_articles': 2,
            'neutral_articles': 1,
            'total_articles_analyzed': 4,
            'key_topics': ['port congestion', 'raw material shortages', 'trade agreements'],
            'disruption_alerts': [
                {
                    'disruption_type': 'Port Congestion',
                    'severity': 'High',
                    'article_count': 1,
                    'recommended_actions': [
                        'Consider alternative shipping routes',
                        'Increase safety stock levels',
                        'Communicate delays to customers proactively'
                    ]
                },
                {
                    'disruption_type': 'Raw Material Shortage',
                    'severity': 'Medium',
                    'article_count': 1,
                    'recommended_actions': [
                        'Secure alternative material sources',
                        'Consider material substitutions',
                        'Increase raw material inventory'
                    ]
                }
            ],
            'regional_impacts': {
                'Asia': {
                    'impact_level': 'High',
                    'article_count': 1,
                    'key_issues': ['Congestion', 'Delay']
                }
            },
            'trending_issues': ['port delays', 'material costs', 'shipping efficiency']
        }