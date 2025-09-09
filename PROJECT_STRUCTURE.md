# Supply Chain Intelligence Agent - Project Structure

This document provides an overview of the project structure and organization.

## 📁 Directory Structure

```
supply-chain-intelligence-agent/
├── 📄 README.md                          # Main project documentation
├── 📄 LICENSE                            # MIT License
├── 📄 CONTRIBUTING.md                     # Contribution guidelines
├── 📄 SETUP.md                           # Detailed setup instructions
├── 📄 PROJECT_STRUCTURE.md               # This file
├── 📄 requirements.txt                   # Python dependencies
├── 📄 .gitignore                         # Git ignore rules
│
├── 📁 src/                               # Source code
│   ├── 📁 agent/                         # Core agent implementation
│   │   ├── 📄 supply_chain_agent.py      # Main agent orchestration
│   │   └── 📁 services/                  # External service integrations
│   │       ├── 📄 weather_service.py     # Weather risk assessment
│   │       ├── 📄 market_service.py      # Market data analysis
│   │       ├── 📄 supplier_service.py    # Supplier performance tracking
│   │       └── 📄 news_service.py        # News sentiment analysis
│   │
│   └── 📁 lambda/                        # AWS Lambda functions
│       ├── 📄 supply_chain_handler.py    # Main Lambda handler
│       └── 📄 dashboard_api.py           # Dashboard API handler
│
├── 📁 dashboard/                         # Web dashboard
│   ├── 📄 README.md                      # Dashboard documentation
│   ├── 📄 local_server.py               # Local development server
│   ├── 📄 configure.py                  # Configuration script
│   └── 📁 frontend/                      # Frontend assets
│       ├── 📄 index.html                # Main dashboard page
│       ├── 📄 styles.css                # Dashboard styling
│       └── 📄 dashboard.js              # Dashboard functionality
│
├── 📁 infrastructure/                    # AWS infrastructure
│   └── 📄 cloudformation-template.yaml  # CloudFormation template
│
├── 📁 scripts/                          # Utility scripts
│   ├── 📄 deploy.py                     # Deployment automation
│   └── 📄 setup_github.py              # GitHub repository setup
│
├── 📁 examples/                         # Usage examples and tests
│   ├── 📄 test_agent.py                 # Agent testing script
│   └── 📄 api_usage_examples.py         # API usage examples
│
├── 📁 config/                           # Configuration files
│   └── 📄 bedrock-agent-config.json     # Bedrock Agent configuration
│
├── 📁 docs/                             # Documentation
│   ├── 📄 ARCHITECTURE.md               # Technical architecture
│   └── 📄 API.md                        # API documentation
│
└── 📁 .github/                          # GitHub configuration
    ├── 📄 pull_request_template.md      # PR template
    ├── 📁 ISSUE_TEMPLATE/                # Issue templates
    │   ├── 📄 bug_report.md             # Bug report template
    │   └── 📄 feature_request.md        # Feature request template
    └── 📁 workflows/                     # GitHub Actions
        └── 📄 test.yml                  # Automated testing
```

## 🧩 Component Overview

### Core Agent (`src/agent/`)
The heart of the supply chain intelligence system.

**Main Components:**
- `supply_chain_agent.py` - Central orchestration and AI reasoning
- `services/` - Modular service integrations for different data sources

**Key Features:**
- Amazon Bedrock integration for AI decision-making
- Multi-source data aggregation and analysis
- Automated action execution
- Historical data tracking

### Service Modules (`src/agent/services/`)
Specialized modules for different data sources and risk factors.

**Weather Service** (`weather_service.py`)
- OpenWeatherMap API integration
- Weather-related supply chain risk assessment
- Location-specific weather impact analysis

**Market Service** (`market_service.py`)
- Alpha Vantage API for commodity prices
- Economic indicator tracking
- Market volatility assessment

**Supplier Service** (`supplier_service.py`)
- Supplier performance metrics
- Risk assessment and scoring
- Mock data with ERP integration patterns

**News Service** (`news_service.py`)
- News API integration
- Sentiment analysis for supply chain news
- Disruption pattern detection

### Lambda Functions (`src/lambda/`)
AWS Lambda handlers for serverless execution.

**Supply Chain Handler** (`supply_chain_handler.py`)
- Main API endpoint for supply chain analysis
- Bedrock Agent integration
- Action execution handling

**Dashboard API** (`dashboard_api.py`)
- Optimized endpoints for dashboard data
- Historical data aggregation
- Performance metrics calculation

### Web Dashboard (`dashboard/`)
Professional web interface for monitoring and control.

**Frontend** (`dashboard/frontend/`)
- Responsive HTML5/CSS3/JavaScript dashboard
- Chart.js for data visualization
- Real-time updates and interactivity

**Local Development** (`local_server.py`)
- Local development server with mock data
- API endpoint simulation
- Hot reloading for development

### Infrastructure (`infrastructure/`)
AWS infrastructure as code.

**CloudFormation Template** (`cloudformation-template.yaml`)
- Complete AWS stack definition
- Lambda functions, API Gateway, S3, CloudFront
- IAM roles and permissions
- Monitoring and logging setup

### Scripts (`scripts/`)
Automation and utility scripts.

**Deployment** (`deploy.py`)
- Automated AWS deployment
- Package management
- Configuration handling

**GitHub Setup** (`setup_github.py`)
- Repository initialization
- GitHub templates and workflows
- Issue and PR template creation

### Examples (`examples/`)
Testing and usage examples.

**Test Agent** (`test_agent.py`)
- Local agent testing
- Service validation
- API endpoint testing

**API Examples** (`api_usage_examples.py`)
- Comprehensive API usage examples
- Integration patterns
- Best practices demonstration

### Configuration (`config/`)
Configuration files and templates.

**Bedrock Agent Config** (`bedrock-agent-config.json`)
- Amazon Bedrock Agent configuration
- Action group definitions
- Prompt templates

### Documentation (`docs/`)
Comprehensive project documentation.

**Architecture** (`ARCHITECTURE.md`)
- Technical architecture overview
- Component interactions
- Data flow diagrams

**API Documentation** (`API.md`)
- Complete API reference
- Request/response examples
- Error handling guide

## 🔄 Data Flow

### 1. Analysis Request
```
User/Schedule → API Gateway → Lambda → Supply Chain Agent
```

### 2. Data Collection
```
Agent → Service Modules → External APIs → Data Aggregation
```

### 3. AI Processing
```
Aggregated Data → Amazon Bedrock → AI Analysis → Recommendations
```

### 4. Action Execution
```
Recommendations → Action Handlers → ERP Systems → Result Logging
```

### 5. Dashboard Display
```
S3 Storage → Dashboard API → Frontend → User Interface
```

## 🛠️ Development Workflow

### Local Development
1. **Setup Environment**
   ```bash
   pip install -r requirements.txt
   ```

2. **Test Agent Locally**
   ```bash
   python examples/test_agent.py --mode local
   ```

3. **Run Dashboard**
   ```bash
   cd dashboard
   python local_server.py
   ```

### AWS Deployment
1. **Deploy Infrastructure**
   ```bash
   python scripts/deploy.py --environment dev
   ```

2. **Configure Dashboard**
   ```bash
   python dashboard/configure.py --stack-name your-stack --deploy
   ```

### GitHub Setup
1. **Initialize Repository**
   ```bash
   python scripts/setup_github.py
   ```

2. **Push to GitHub**
   ```bash
   git push -u origin main
   ```

## 📦 Dependencies

### Python Packages (`requirements.txt`)
- `boto3` - AWS SDK for Python
- `requests` - HTTP library for API calls
- `python-dateutil` - Date/time utilities
- `numpy` - Numerical computing (optional ML features)

### External APIs
- **OpenWeatherMap** - Weather data (optional, has fallback)
- **News API** - Supply chain news (optional, has fallback)
- **Alpha Vantage** - Market data (optional, has fallback)

### AWS Services
- **Amazon Bedrock** - AI reasoning and decision-making
- **AWS Lambda** - Serverless compute
- **Amazon S3** - Storage and static hosting
- **API Gateway** - REST API endpoints
- **CloudFront** - Global content delivery
- **EventBridge** - Scheduled triggers
- **CloudWatch** - Monitoring and logging

## 🎯 Key Design Principles

### Modularity
- Each service is independent and replaceable
- Clear interfaces between components
- Easy to add new data sources

### Scalability
- Serverless architecture scales automatically
- Stateless design for horizontal scaling
- Efficient data storage and retrieval

### Reliability
- Graceful fallbacks for external API failures
- Comprehensive error handling
- Health checks and monitoring

### Extensibility
- Plugin architecture for new services
- Configuration-driven behavior
- API-first design for integrations

### Demo-Friendly
- Professional UI for presentations
- Realistic mock data for testing
- Interactive features for engagement

This structure provides a solid foundation for the Supply Chain Intelligence Agent while maintaining flexibility for future enhancements and integrations.