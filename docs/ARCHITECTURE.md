# Supply Chain Intelligence Agent - Architecture

This document provides a detailed technical overview of the Supply Chain Intelligence Agent architecture, designed for the AWS AI Agent Global Hackathon.

## 🏗️ High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        User Interface                          │
├─────────────────────────────────────────────────────────────────┤
│  Web Dashboard (CloudFront + S3)  │  API Clients & Integrations │
└─────────────────┬───────────────────┴─────────────────┬─────────┘
                  │                                     │
┌─────────────────▼─────────────────────────────────────▼─────────┐
│                     API Gateway                                 │
├─────────────────────────────────────────────────────────────────┤
│  /supply-chain  │  /dashboard/*  │  /bedrock-agent  │  /health  │
└─────────────────┬─────────────────┬─────────────────┬───────────┘
                  │                 │                 │
┌─────────────────▼─────────────────▼─────────────────▼───────────┐
│                      AWS Lambda Functions                      │
├─────────────────────────────────────────────────────────────────┤
│  Supply Chain   │  Dashboard API  │  Bedrock Agent  │  Scheduler│
│  Agent Handler  │  Handler        │  Handler        │  Handler  │
└─────────────────┬─────────────────┬─────────────────┬───────────┘
                  │                 │                 │
┌─────────────────▼─────────────────────────────────────────────┐
│                  Core Agent Engine                           │
├───────────────────────────────────────────────────────────────┤
│                Amazon Bedrock (Claude/Nova)                  │
│              AI Reasoning & Decision Making                   │
└─────────────────┬─────────────────────────────────────────────┘
                  │
┌─────────────────▼─────────────────────────────────────────────┐
│                   Data Sources Layer                         │
├───────────────────────────────────────────────────────────────┤
│  Weather API  │  Market Data  │  Supplier DB  │  News API     │
│  (OpenWeather)│  (Alpha Vant) │  (Mock/ERP)   │  (News API)   │
└───────────────────────────────────────────────────────────────┘
                  │
┌─────────────────▼─────────────────────────────────────────────┐
│                   Storage & Analytics                        │
├───────────────────────────────────────────────────────────────┤
│  Amazon S3 (Historical Data, Logs, Dashboard Assets)         │
│  CloudWatch (Monitoring, Metrics, Dashboards)                │
└───────────────────────────────────────────────────────────────┘
```

## 🧠 Core Components

### 1. Supply Chain Agent (`src/agent/supply_chain_agent.py`)

**Purpose**: Central orchestration engine that coordinates all supply chain analysis

**Key Responsibilities**:
- Aggregate data from all service modules
- Construct comprehensive analysis prompts for Bedrock
- Process AI responses and extract actionable insights
- Execute automated procurement actions
- Store analysis results for historical tracking

**Integration Points**:
- Amazon Bedrock for AI reasoning
- Service modules for data collection
- S3 for result storage
- Lambda for serverless execution

### 2. Service Modules (`src/agent/services/`)

#### Weather Service (`weather_service.py`)
- **Data Source**: OpenWeatherMap API
- **Analysis**: Weather-related supply chain risks
- **Risk Factors**: Storms, temperature extremes, visibility
- **Output**: Location-specific weather risk assessments

#### Market Service (`market_service.py`)
- **Data Source**: Alpha Vantage API
- **Analysis**: Commodity prices and economic indicators
- **Risk Factors**: Price volatility, inflation, market trends
- **Output**: Market impact assessments and cost projections

#### Supplier Service (`supplier_service.py`)
- **Data Source**: Mock supplier database (extensible to ERP systems)
- **Analysis**: Supplier performance metrics and risk assessment
- **Risk Factors**: Delivery performance, quality scores, financial health
- **Output**: Supplier scorecards and risk rankings

#### News Service (`news_service.py`)
- **Data Source**: News API
- **Analysis**: Supply chain sentiment and disruption detection
- **Risk Factors**: Negative sentiment, disruption keywords, regional impacts
- **Output**: Sentiment scores and disruption alerts

### 3. AI Reasoning Engine

#### Amazon Bedrock Integration
- **Model**: Claude-3-Sonnet (primary) / Nova (alternative)
- **Function**: Complex reasoning over multi-source data
- **Input**: Structured analysis prompts with contextual data
- **Output**: Actionable recommendations and risk assessments

#### Prompt Engineering
```python
analysis_prompt = f"""
You are a Supply Chain Intelligence Agent. Analyze:

WEATHER RISKS: {weather_data}
MARKET CONDITIONS: {market_data}  
SUPPLIER PERFORMANCE: {supplier_data}
NEWS SENTIMENT: {news_data}
CURRENT INVENTORY: {inventory_data}
DEMAND FORECAST: {demand_data}

Provide:
1. Risk Assessment (High/Medium/Low)
2. Disruption Predictions (timeline and impact)
3. Procurement Recommendations (what, when, from whom)
4. Cost Impact Analysis
5. Automated Actions to Execute
"""
```

## 🌐 Web Dashboard Architecture

### Frontend (`dashboard/frontend/`)

#### Technology Stack
- **HTML5**: Semantic structure and accessibility
- **CSS3**: Responsive design with CSS Grid and Flexbox
- **Vanilla JavaScript**: No framework dependencies for simplicity
- **Chart.js**: Interactive data visualizations
- **Font Awesome**: Professional iconography

#### Component Structure
```
dashboard/frontend/
├── index.html          # Main dashboard layout
├── styles.css          # Responsive styling and themes
├── dashboard.js        # Core dashboard functionality
└── config.js           # API endpoint configuration (auto-generated)
```

#### Key Features
- **Real-time Updates**: Auto-refresh every 5 minutes (30 seconds in dev)
- **Responsive Design**: Mobile-first approach with breakpoints
- **Interactive Charts**: Hover effects and drill-down capabilities
- **Action Execution**: Direct integration with agent recommendations
- **Error Handling**: Graceful fallbacks and user feedback

### Backend API (`src/lambda/dashboard_api.py`)

#### Optimized Endpoints
- `GET /dashboard/data` - Complete dashboard dataset
- `GET /dashboard/suppliers` - Detailed supplier information
- `GET /dashboard/locations` - Geographic status overview
- `GET /dashboard/health` - System health monitoring

#### Performance Optimizations
- **Data Aggregation**: Single API call for complete dashboard
- **Caching Strategy**: Intelligent caching of external API calls
- **Response Compression**: Optimized JSON payloads
- **Error Resilience**: Fallback data for service failures

## 🚀 Deployment Architecture

### AWS Infrastructure (`infrastructure/cloudformation-template.yaml`)

#### Core Services
- **Lambda Functions**: Serverless compute for all agent operations
- **API Gateway**: RESTful API endpoints with CORS support
- **S3 Buckets**: Data storage and static website hosting
- **CloudFront**: Global CDN for dashboard distribution
- **EventBridge**: Scheduled analysis triggers
- **CloudWatch**: Monitoring, logging, and alerting

#### Security Model
- **IAM Roles**: Least-privilege access for all services
- **VPC Integration**: Optional private networking
- **API Authentication**: Configurable API key protection
- **Data Encryption**: At-rest and in-transit encryption

#### Scalability Design
- **Auto-scaling**: Lambda concurrent execution limits
- **Global Distribution**: CloudFront edge locations
- **Data Partitioning**: S3 lifecycle policies for cost optimization
- **Rate Limiting**: API Gateway throttling protection

## 🔄 Data Flow

### 1. Analysis Trigger
```
EventBridge Schedule → Lambda Function → Supply Chain Agent
```

### 2. Data Collection
```
Agent → Weather Service → OpenWeatherMap API
      → Market Service → Alpha Vantage API  
      → Supplier Service → Mock Database
      → News Service → News API
```

### 3. AI Processing
```
Aggregated Data → Bedrock Prompt → Claude/Nova → Structured Response
```

### 4. Action Execution
```
AI Recommendations → Action Validator → ERP Integration → Result Logging
```

### 5. Dashboard Update
```
S3 Storage → Dashboard API → Frontend → User Interface
```

## 🔧 Extension Points

### Adding New Data Sources
1. Create new service module in `src/agent/services/`
2. Implement standard interface methods
3. Add integration to main agent class
4. Update dashboard API for new data types

### Custom Risk Models
1. Extend existing service risk assessment methods
2. Add new risk factors to analysis prompts
3. Update dashboard visualizations
4. Configure alert thresholds

### ERP Integration
1. Replace mock supplier service with real ERP connector
2. Implement authentication and rate limiting
3. Add data transformation layers
4. Configure error handling and retries

### Advanced Analytics
1. Add machine learning models for prediction
2. Implement time-series analysis
3. Create custom risk scoring algorithms
4. Add anomaly detection capabilities

## 📊 Monitoring & Observability

### CloudWatch Integration
- **Metrics**: Function duration, error rates, API latency
- **Logs**: Structured logging with correlation IDs
- **Alarms**: Automated alerting for system issues
- **Dashboards**: Real-time operational visibility

### Performance Monitoring
- **Response Times**: API endpoint performance tracking
- **Error Rates**: Service availability monitoring
- **Cost Tracking**: Resource utilization optimization
- **User Analytics**: Dashboard usage patterns

## 🔒 Security Considerations

### Data Protection
- **API Keys**: Stored in environment variables
- **Sensitive Data**: No PII in logs or storage
- **Access Control**: Role-based permissions
- **Audit Trail**: Complete action logging

### Network Security
- **HTTPS Only**: All communications encrypted
- **CORS Policy**: Restricted cross-origin access
- **Rate Limiting**: DDoS protection
- **Input Validation**: Sanitized user inputs

## 🎯 Hackathon Optimization

### Demo-Friendly Features
- **Visual Impact**: Professional dashboard with real-time updates
- **Interactive Elements**: Clickable actions and drill-down capabilities
- **Realistic Data**: Meaningful scenarios and use cases
- **Mobile Ready**: Responsive design for any device

### Judge Appeal Factors
- **Technical Sophistication**: Advanced AI integration with multiple AWS services
- **Business Value**: Clear ROI and measurable impact
- **Scalability**: Production-ready architecture
- **Innovation**: Novel approach to supply chain optimization

This architecture provides a robust, scalable foundation for the Supply Chain Intelligence Agent while maintaining the flexibility needed for hackathon demonstration and future enhancement.