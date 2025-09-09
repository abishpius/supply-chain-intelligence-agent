# Supply Chain Intelligence Agent - API Documentation

This document provides comprehensive API documentation for the Supply Chain Intelligence Agent.

## 🌐 Base URLs

### Production
```
https://your-api-gateway-id.execute-api.region.amazonaws.com/prod
```

### Development
```
https://your-api-gateway-id.execute-api.region.amazonaws.com/dev
```

### Local Development
```
http://localhost:8000/api
```

## 🔐 Authentication

Currently, the API uses open access for hackathon demonstration. In production, implement:
- API Key authentication via `x-api-key` header
- AWS IAM authentication for internal services
- JWT tokens for user-specific operations

## 📋 API Endpoints

### 1. Supply Chain Analysis

#### `POST /supply-chain`

Perform comprehensive supply chain risk analysis.

**Request Body:**
```json
{
  "request_type": "analyze",
  "locations": ["Shanghai", "Rotterdam", "Los Angeles"],
  "current_inventory": {
    "electronics_components": {
      "microprocessors": {"stock": 1500, "reorder_point": 500},
      "memory_modules": {"stock": 3000, "reorder_point": 1000}
    },
    "raw_materials": {
      "steel": {"stock": 50000, "unit": "kg", "reorder_point": 15000}
    }
  },
  "demand_forecast": {
    "next_30_days": {
      "electronics_components": 2000,
      "raw_materials": 35000
    },
    "next_90_days": {
      "electronics_components": 7500,
      "raw_materials": 120000
    }
  }
}
```

**Response:**
```json
{
  "analysis_results": {
    "overall_risk_level": "Medium",
    "weather_risks": {
      "overall_risk_level": "Low",
      "location_risks": [
        {
          "location": "Shanghai",
          "risk_level": "Medium",
          "risk_factors": ["High humidity affecting storage"],
          "recommended_actions": ["Check warehouse humidity controls"]
        }
      ]
    },
    "supplier_performance": {
      "overall_supply_health": "Good",
      "supplier_scores": {
        "SUPP001": {
          "overall_score": 92.1,
          "grade": "A",
          "on_time_delivery_rate": 95.0
        }
      }
    },
    "market_conditions": {
      "supply_chain_impact": "Medium",
      "commodity_prices": {
        "steel": {
          "current_price": 650.00,
          "unit": "USD/ton"
        }
      }
    },
    "recommendations": [
      "Consider increasing safety stock for microprocessors",
      "Evaluate alternative suppliers for steel"
    ],
    "automated_actions": [
      {
        "type": "increase_order",
        "item": "microprocessors",
        "quantity": 500,
        "supplier": "SUPP001",
        "cost_impact": 25000
      }
    ]
  },
  "timestamp": "2024-01-15T10:30:00Z"
}
```

#### `POST /supply-chain` (Execute Actions)

Execute automated procurement actions.

**Request Body:**
```json
{
  "request_type": "execute_actions",
  "recommendations": {
    "automated_actions": [
      {
        "type": "increase_order",
        "item": "steel",
        "quantity": 1000,
        "supplier": "SUPP002"
      }
    ]
  }
}
```

**Response:**
```json
{
  "execution_results": {
    "execution_summary": [
      {
        "action": {
          "type": "increase_order",
          "item": "steel",
          "quantity": 1000
        },
        "result": {
          "status": "success",
          "message": "Increased order for steel by 1000 units",
          "estimated_cost_impact": 650000
        },
        "timestamp": "2024-01-15T10:35:00Z"
      }
    ],
    "total_actions": 1,
    "successful_actions": 1
  }
}
```

### 2. Dashboard API

#### `GET /dashboard/data`

Get comprehensive dashboard data including current analysis, historical trends, and performance metrics.

**Query Parameters:**
- `locations` (optional): Comma-separated list of locations
- `timeframe` (optional): Historical data timeframe (7d, 30d, 90d)

**Response:**
```json
{
  "current_analysis": {
    "overall_risk_level": "Medium",
    "weather_risks": {...},
    "supplier_performance": {...},
    "market_conditions": {...}
  },
  "historical_risk_data": {
    "overall": [2.1, 2.3, 1.8, 2.5, 2.2, 1.9, 2.4],
    "weather": [1.2, 1.8, 1.1, 2.1, 1.5, 1.0, 1.7],
    "supplier": [2.0, 2.1, 2.3, 2.0, 2.4, 2.2, 2.1],
    "market": [2.5, 2.2, 2.0, 2.8, 2.3, 2.1, 2.6],
    "dates": ["2024-01-09", "2024-01-10", "2024-01-11", "2024-01-12", "2024-01-13", "2024-01-14", "2024-01-15"]
  },
  "recent_actions": [
    {
      "id": "action_001",
      "type": "Increase Order",
      "description": "Increased steel order by 15%",
      "status": "executed",
      "timestamp": "2024-01-15T08:30:00Z",
      "cost_impact": 25000
    }
  ],
  "performance_metrics": {
    "total_cost_savings": 125000,
    "risk_reduction_percentage": 18,
    "on_time_delivery_rate": 94.2,
    "automated_actions_success_rate": 96.8
  },
  "alerts": [
    {
      "id": "alert_weather",
      "type": "warning",
      "title": "Weather Alert: Port Congestion",
      "message": "Shanghai port experiencing delays",
      "timestamp": "2024-01-15T09:00:00Z"
    }
  ],
  "timestamp": "2024-01-15T10:30:00Z"
}
```

#### `GET /dashboard/suppliers`

Get detailed supplier performance information.

**Response:**
```json
{
  "suppliers": [
    {
      "id": "SUPP001",
      "name": "Global Manufacturing Corp",
      "location": "Shanghai, China",
      "category": "Electronics Components",
      "score": 92.1,
      "grade": "A",
      "on_time_rate": 95.0,
      "quality_score": 94.2,
      "risk_level": "Low",
      "contract_value": 2500000
    }
  ],
  "summary": {
    "total_suppliers": 3,
    "average_score": 85.6,
    "high_risk_count": 1,
    "total_contract_value": 5250000
  }
}
```

#### `GET /dashboard/locations`

Get status information for all monitored locations.

**Response:**
```json
{
  "Shanghai": {
    "status": "warning",
    "issues": ["Port congestion", "Weather alerts"],
    "suppliers_count": 2,
    "last_updated": "2024-01-15T10:30:00Z"
  },
  "Rotterdam": {
    "status": "operational",
    "issues": [],
    "suppliers_count": 1,
    "last_updated": "2024-01-15T10:30:00Z"
  }
}
```

#### `GET /dashboard/health`

System health check endpoint.

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2024-01-15T10:30:00Z",
  "version": "1.0.0",
  "services": {
    "bedrock": "connected",
    "s3": "connected",
    "weather_api": "operational",
    "news_api": "operational"
  }
}
```

### 3. Bedrock Agent Integration

#### Agent Action Group Schema

The agent supports the following action group operations:

**analyze-supply-chain**
- Performs comprehensive supply chain analysis
- Parameters: locations, inventory, demand_forecast
- Returns: Risk assessments and recommendations

**execute-actions**
- Executes automated procurement actions
- Parameters: recommendations (JSON string)
- Returns: Execution results and status

**get-supplier-alternatives**
- Finds alternative suppliers for a category
- Parameters: supplier_id, category
- Returns: List of alternative suppliers with ratings

## 📊 Data Models

### Risk Level Enum
```
"Low" | "Medium" | "High" | "Critical"
```

### Action Status Enum
```
"pending" | "executing" | "executed" | "failed"
```

### Location Status Enum
```
"operational" | "warning" | "critical"
```

### Supplier Grade Enum
```
"A" | "B" | "C" | "D" | "F"
```

## ⚠️ Error Handling

### Standard Error Response
```json
{
  "error": "Error description",
  "error_code": "SPECIFIC_ERROR_CODE",
  "timestamp": "2024-01-15T10:30:00Z",
  "request_id": "req_12345"
}
```

### Common Error Codes

| Code | Description | HTTP Status |
|------|-------------|-------------|
| `INVALID_REQUEST` | Malformed request body | 400 |
| `MISSING_PARAMETERS` | Required parameters missing | 400 |
| `UNAUTHORIZED` | Invalid or missing API key | 401 |
| `RATE_LIMIT_EXCEEDED` | Too many requests | 429 |
| `BEDROCK_ERROR` | AI service unavailable | 503 |
| `EXTERNAL_API_ERROR` | External service failure | 503 |
| `INTERNAL_ERROR` | Unexpected server error | 500 |

## 🔄 Rate Limits

### Current Limits (Hackathon)
- **Analysis Requests**: 60 per minute
- **Dashboard Data**: 120 per minute
- **Action Execution**: 10 per minute

### Headers
```
X-RateLimit-Limit: 60
X-RateLimit-Remaining: 45
X-RateLimit-Reset: 1642248000
```

## 📝 Request/Response Examples

### cURL Examples

**Basic Analysis:**
```bash
curl -X POST https://api.example.com/supply-chain \
  -H "Content-Type: application/json" \
  -d '{
    "request_type": "analyze",
    "locations": ["Shanghai", "Rotterdam"]
  }'
```

**Dashboard Data:**
```bash
curl -X GET https://api.example.com/dashboard/data \
  -H "Accept: application/json"
```

**Execute Action:**
```bash
curl -X POST https://api.example.com/supply-chain \
  -H "Content-Type: application/json" \
  -d '{
    "request_type": "execute_actions",
    "recommendations": {
      "automated_actions": [{
        "type": "increase_order",
        "item": "steel",
        "quantity": 1000
      }]
    }
  }'
```

### JavaScript Examples

**Using Fetch API:**
```javascript
// Get dashboard data
const response = await fetch('/api/dashboard/data');
const data = await response.json();

// Execute supply chain analysis
const analysisResponse = await fetch('/api/supply-chain', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    request_type: 'analyze',
    locations: ['Shanghai', 'Rotterdam', 'Los Angeles']
  })
});
const analysis = await analysisResponse.json();
```

### Python Examples

**Using requests library:**
```python
import requests

# Supply chain analysis
response = requests.post('https://api.example.com/supply-chain', json={
    'request_type': 'analyze',
    'locations': ['Shanghai', 'Rotterdam', 'Los Angeles'],
    'current_inventory': {
        'electronics': 5000,
        'materials': 8000
    }
})
analysis = response.json()

# Get supplier data
suppliers = requests.get('https://api.example.com/dashboard/suppliers')
supplier_data = suppliers.json()
```

## 🧪 Testing

### Health Check
Always start with a health check to verify API availability:
```bash
curl https://api.example.com/dashboard/health
```

### Mock Data
The API includes comprehensive mock data for testing:
- Realistic supplier performance metrics
- Historical risk trend data
- Sample automated actions
- News sentiment analysis

### Local Testing
Use the local development server for testing:
```bash
cd dashboard
python local_server.py
# API available at http://localhost:8000/api
```

## 📚 SDK and Libraries

### Official Libraries
- **Python**: `supply-chain-agent-python` (coming soon)
- **JavaScript**: `supply-chain-agent-js` (coming soon)
- **Go**: `supply-chain-agent-go` (coming soon)

### Community Libraries
- Check the GitHub repository for community-contributed SDKs
- Submit your own SDK for inclusion

## 🔄 Versioning

The API uses semantic versioning:
- **Major**: Breaking changes
- **Minor**: New features, backward compatible
- **Patch**: Bug fixes, backward compatible

Current version: `v1.0.0`

### Version Headers
```
API-Version: 1.0.0
```

## 📞 Support

### Documentation
- API documentation: This document
- Architecture guide: `docs/ARCHITECTURE.md`
- Setup guide: `SETUP.md`

### Issues
- Report bugs on GitHub Issues
- Feature requests welcome
- Include API version and request/response examples

### Community
- Join discussions on GitHub Discussions
- Share integration examples
- Help other developers

This API provides comprehensive access to the Supply Chain Intelligence Agent's capabilities, enabling integration with existing systems and custom applications.