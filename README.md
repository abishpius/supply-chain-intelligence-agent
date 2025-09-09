# Supply Chain Intelligence Agent

An AI-powered agent that monitors supply chain risks, predicts disruptions, and automatically optimizes procurement strategies using AWS services.

## Features

- **Real-time Risk Monitoring**: Tracks weather, geopolitical, and market risks
- **Predictive Analytics**: Uses historical data to forecast supply disruptions
- **Automated Procurement**: Suggests and executes procurement adjustments
- **Supplier Performance**: Monitors and scores supplier reliability
- **Cost Optimization**: Identifies cost-saving opportunities across the supply chain
- **Interactive Dashboard**: Real-time web dashboard with charts, alerts, and controls
- **Historical Analytics**: Trend analysis and performance tracking

## Architecture

- **Amazon Bedrock**: LLM reasoning for decision-making
- **Amazon Bedrock AgentCore**: Agent orchestration
- **AWS Lambda**: API integrations and data processing
- **Amazon S3**: Data storage and analytics
- **API Gateway**: External integrations and webhooks
- **CloudFront**: Dashboard hosting and global distribution
- **Interactive Dashboard**: Real-time monitoring and control interface

## Demo APIs Used

- OpenWeatherMap API (weather disruptions)
- News API (supply chain news)
- Alpha Vantage (commodity prices)
- REST Countries API (geopolitical data)
- Mock supplier APIs (performance metrics)

## Getting Started

1. Set up AWS credentials
2. Deploy using: `python scripts/deploy.py --environment dev`
3. Configure API keys for external services (optional)
4. Access the dashboard at the provided CloudFront URL
5. Monitor and control your supply chain in real-time

## Dashboard Features

- **Risk Overview**: Real-time risk levels across all categories
- **Interactive Charts**: Historical trends and commodity prices
- **Supplier Performance**: Live supplier scorecards and metrics
- **Automated Actions**: View and execute AI recommendations
- **News Sentiment**: Supply chain news analysis and alerts
- **Global Status**: Geographic view of supply chain locations

## Extensibility

The agent is designed to easily integrate with real supplier APIs:
- SAP Ariba
- Oracle Supply Chain
- Custom ERP systems
- Supplier portals

## 🌟 Star This Repository

If you find this project helpful for your supply chain optimization needs, please give it a star! ⭐

## 🤝 Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for details on:
- Setting up the development environment
- Submitting bug reports and feature requests
- Creating pull requests
- Code style guidelines

## 📋 Issues and Support

- **Bug Reports**: Use the [bug report template](.github/ISSUE_TEMPLATE/bug_report.md)
- **Feature Requests**: Use the [feature request template](.github/ISSUE_TEMPLATE/feature_request.md)
- **Questions**: Start a [GitHub Discussion](../../discussions)

## 🏆 Hackathon Submission

This project was created for the **AWS AI Agent Global Hackathon**. Key highlights:

### ✨ Innovation
- Novel AI-powered supply chain optimization
- Real-time risk assessment and automated actions
- Multi-source data integration with intelligent reasoning

### 🛠️ Technical Excellence
- Amazon Bedrock integration for advanced AI reasoning
- Serverless architecture with AWS Lambda and API Gateway
- Professional web dashboard with real-time updates
- Comprehensive API with full documentation

### 💼 Business Impact
- Measurable cost savings through automated optimization
- Risk reduction via predictive analytics
- Improved supplier performance monitoring
- Enhanced decision-making with AI insights

### 🎯 Demo Ready
- Interactive web dashboard for live demonstrations
- Real-time data updates and visualizations
- Mobile-responsive design for any presentation setup
- Comprehensive test scenarios and mock data

## 📊 Project Stats

![GitHub stars](https://img.shields.io/github/stars/yourusername/supply-chain-intelligence-agent)
![GitHub forks](https://img.shields.io/github/forks/yourusername/supply-chain-intelligence-agent)
![GitHub issues](https://img.shields.io/github/issues/yourusername/supply-chain-intelligence-agent)
![GitHub license](https://img.shields.io/github/license/yourusername/supply-chain-intelligence-agent)

## 🔗 Links

- **API Documentation**: [docs/API.md](docs/API.md)
- **Architecture Guide**: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)
- **Setup Guide**: [SETUP.md](SETUP.md)
- **Dashboard Demo**: Run `cd dashboard && python local_server.py`