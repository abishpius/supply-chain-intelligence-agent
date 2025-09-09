# Supply Chain Intelligence Agent - Setup Guide

This guide will help you deploy and configure the Supply Chain Intelligence Agent for the AWS AI Agent Global Hackathon.

## 🏗️ Architecture Overview

The agent uses:
- **Amazon Bedrock** (Claude/Nova) for AI reasoning
- **Amazon Bedrock AgentCore** for orchestration
- **AWS Lambda** for serverless execution
- **Amazon S3** for data storage
- **API Gateway** for REST API access
- **EventBridge** for scheduled analysis

## 📋 Prerequisites

### AWS Account Setup
1. AWS account with appropriate permissions
2. AWS CLI configured with credentials
3. Python 3.9+ installed locally
4. Boto3 and other dependencies (see requirements.txt)

### Required AWS Permissions
Your AWS user/role needs permissions for:
- Bedrock (InvokeModel)
- Lambda (CreateFunction, UpdateFunction, InvokeFunction)
- S3 (CreateBucket, GetObject, PutObject)
- CloudFormation (CreateStack, UpdateStack)
- API Gateway (CreateRestApi, CreateDeployment)
- EventBridge (CreateRule, PutTargets)
- IAM (CreateRole, AttachRolePolicy)

### External API Keys (Optional)
For enhanced functionality, obtain API keys from:
- [OpenWeatherMap](https://openweathermap.org/api) (free tier available)
- [News API](https://newsapi.org/) (free tier available)
- [Alpha Vantage](https://www.alphavantage.co/) (free tier available)

*Note: The agent works with mock data if no API keys are provided.*

## 🚀 Quick Start Deployment

### 1. Clone and Setup
```bash
git clone <your-repo>
cd supply-chain-intelligence-agent
pip install -r requirements.txt
```

### 2. Deploy to AWS
```bash
# Basic deployment (uses mock data)
python scripts/deploy.py --environment dev --region us-east-1

# With API keys for real data
python scripts/deploy.py \
  --environment dev \
  --region us-east-1 \
  --openweather-key "your-openweather-key" \
  --news-key "your-news-api-key" \
  --alphavantage-key "your-alphavantage-key"
```

### 3. Test the Deployment
```bash
# Test locally first
python examples/test_agent.py --mode local

# Test the deployed API (replace with your endpoint)
python examples/test_agent.py --mode api --endpoint "https://your-api-url/dev/supply-chain"
```

## 🔧 Configuration Options

### Environment Variables
The Lambda functions use these environment variables:
- `S3_BUCKET_NAME`: Data storage bucket
- `OPENWEATHER_API_KEY`: Weather data API key
- `NEWS_API_KEY`: News sentiment API key
- `ALPHA_VANTAGE_API_KEY`: Market data API key
- `ENVIRONMENT`: Deployment environment (dev/staging/prod)

### Customizing Analysis Parameters
Edit `src/agent/supply_chain_agent.py` to modify:
- Risk assessment thresholds
- Automated action triggers
- Analysis frequency
- Data sources and weights

## 🤖 Bedrock Agent Integration

### 1. Create Bedrock Agent
Use the AWS Console or CLI to create a Bedrock Agent with:
- Foundation Model: `anthropic.claude-3-sonnet-20240229-v1:0`
- Action Group: Use the Lambda function created by deployment
- API Schema: Use `config/bedrock-agent-config.json`

### 2. Configure Action Group
```bash
# The deployment creates a Bedrock-compatible Lambda function
# Function name: supply-chain-intelligence-bedrock-agent-dev
# Use this in your Bedrock Agent action group configuration
```

### 3. Test Bedrock Agent
```bash
# Test through Bedrock Agent console or API
# Example prompt: "Analyze supply chain risks for our Shanghai and Rotterdam suppliers"
```

## 📊 Usage Examples

### Basic API Call
```python
import requests

response = requests.post(
    "https://your-api-url/dev/supply-chain",
    json={
        "request_type": "analyze",
        "locations": ["Shanghai", "Rotterdam", "Los Angeles"],
        "current_inventory": {
            "electronics": 5000,
            "materials": 8000
        }
    }
)

result = response.json()
print(f"Risk Level: {result['analysis_results']['overall_risk_level']}")
```

### Scheduled Analysis
The deployment automatically sets up EventBridge rules for:
- Every 4 hours: Comprehensive analysis
- Daily: Historical data aggregation
- Weekly: Trend analysis and reporting

### Real-time Integration
```python
# Example webhook handler for real-time alerts
def handle_supply_chain_alert(event):
    # Trigger immediate analysis
    response = requests.post(api_endpoint, json={
        "request_type": "analyze",
        "priority": "high",
        "trigger": "external_alert"
    })
    return response.json()
```

## 🔍 Monitoring and Troubleshooting

### CloudWatch Logs
Monitor these log groups:
- `/aws/lambda/supply-chain-intelligence-agent-dev`
- `/aws/lambda/supply-chain-intelligence-bedrock-agent-dev`
- `/aws/apigateway/supply-chain-intelligence-api-dev`

### CloudWatch Dashboard
Access the auto-created dashboard:
- Dashboard name: `supply-chain-intelligence-dashboard-dev`
- Metrics: Lambda invocations, errors, duration, API Gateway requests

### Common Issues

**1. Bedrock Access Denied**
```bash
# Ensure your region supports Bedrock and you have model access
aws bedrock list-foundation-models --region us-east-1
```

**2. Lambda Timeout**
```bash
# Increase timeout in CloudFormation template if needed
# Current default: 300 seconds (5 minutes)
```

**3. API Gateway CORS Issues**
```bash
# CORS is pre-configured, but check browser developer tools
# Ensure you're using the correct endpoint URL
```

## 🔄 Extending the Agent

### Adding New Data Sources
1. Create a new service in `src/agent/services/`
2. Follow the pattern of existing services
3. Add integration to `supply_chain_agent.py`
4. Update the analysis prompt template

### Custom Risk Models
1. Modify `_assess_weather_risks()` and similar methods
2. Add new risk factors to the analysis
3. Update the Bedrock prompt templates
4. Test with various scenarios

### Integration with ERP Systems
1. Add new Lambda functions for ERP integration
2. Use API Gateway for webhook endpoints
3. Store ERP credentials in AWS Secrets Manager
4. Implement proper error handling and retries

## 📈 Performance Optimization

### Cost Optimization
- Use Lambda reserved concurrency to control costs
- Implement intelligent caching for external API calls
- Use S3 lifecycle policies for data retention
- Monitor Bedrock token usage

### Scaling Considerations
- Lambda concurrent execution limits
- API Gateway throttling limits
- Bedrock model quotas
- S3 request rate limits

## 🔐 Security Best Practices

### API Security
- Implement API key authentication
- Use AWS WAF for API Gateway protection
- Enable CloudTrail for audit logging
- Rotate API keys regularly

### Data Protection
- Enable S3 bucket encryption
- Use VPC endpoints for internal communication
- Implement least-privilege IAM policies
- Regular security assessments

## 🎯 Hackathon Submission Checklist

- [ ] Agent deployed and functional
- [ ] Bedrock integration working
- [ ] API endpoints responding
- [ ] CloudWatch monitoring active
- [ ] Demo data and scenarios prepared
- [ ] Documentation complete
- [ ] Video demo recorded
- [ ] Cost analysis documented

## 🆘 Support and Resources

### AWS Documentation
- [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/)
- [AWS Lambda Developer Guide](https://docs.aws.amazon.com/lambda/)
- [Amazon API Gateway Developer Guide](https://docs.aws.amazon.com/apigateway/)

### Troubleshooting
1. Check CloudWatch logs for errors
2. Verify IAM permissions
3. Test individual components
4. Use AWS X-Ray for tracing (if enabled)

### Community
- AWS AI/ML Community forums
- Bedrock Agent documentation
- Supply chain management best practices

---

## 🏆 Ready for the Hackathon!

Your Supply Chain Intelligence Agent is now ready to:
1. **Analyze** supply chain risks using real-time data
2. **Predict** disruptions with AI reasoning
3. **Automate** procurement decisions
4. **Scale** with AWS serverless architecture
5. **Integrate** with existing business systems

Good luck with your hackathon submission! 🚀