# Supply Chain Intelligence Dashboard

A real-time web dashboard for monitoring and controlling the Supply Chain Intelligence Agent.

## 🚀 Quick Start - Local Development

### 1. Run the Local Server
```bash
# From the project root directory
cd dashboard
python local_server.py
```

### 2. Open Your Browser
Navigate to: `http://localhost:8000`

The dashboard will automatically:
- Load with real supply chain analysis data
- Connect to the local API endpoints
- Refresh every 30 seconds
- Show interactive charts and controls

## 📊 Dashboard Features

### Risk Overview Cards
- **Overall Risk**: Combined risk assessment across all factors
- **Weather Risk**: Weather-related supply chain disruptions
- **Supplier Risk**: Supplier performance and reliability issues
- **Market Risk**: Commodity prices and market volatility

### Interactive Charts
- **Risk Trends**: 7-day historical risk level trends
- **Commodity Prices**: Real-time commodity price changes

### Supplier Performance
- **Supplier Scorecards**: Performance grades and metrics
- **Risk Assessments**: Individual supplier risk levels
- **Contract Values**: Financial exposure by supplier

### Automated Actions
- **Recent Actions**: View executed and pending actions
- **Recommendations**: AI-generated optimization suggestions
- **Action Execution**: Execute recommendations directly from dashboard

### News & Alerts
- **Sentiment Analysis**: Supply chain news sentiment tracking
- **Active Alerts**: Real-time risk and disruption alerts
- **News Feed**: Latest supply chain news and updates

### Global Status
- **Location Monitoring**: Status of all supply chain locations
- **Geographic Risks**: Regional risk assessments
- **Operational Status**: Real-time location health indicators

## 🛠️ Local Development Features

### Mock Data Integration
- Uses real agent analysis with mock external APIs
- Simulates various risk scenarios for testing
- Provides realistic data for development

### API Endpoints (Local)
- `GET /api/dashboard/data` - Complete dashboard data
- `GET /api/dashboard/suppliers` - Supplier performance details
- `GET /api/dashboard/locations` - Location status information
- `GET /api/dashboard/health` - System health check
- `POST /api/supply-chain` - Direct agent analysis

### Development Tools
- **Auto-refresh**: Dashboard updates every 30 seconds
- **CORS Enabled**: No cross-origin issues
- **Error Handling**: Graceful fallbacks for API failures
- **Console Logging**: Detailed logging for debugging

## 🎨 Customization

### Styling
Edit `frontend/styles.css` to customize:
- Color schemes and themes
- Layout and spacing
- Responsive breakpoints
- Animation and transitions

### Functionality
Edit `frontend/dashboard.js` to modify:
- Chart configurations
- Refresh intervals
- API integrations
- User interactions

### Data Sources
Edit `local_server.py` to customize:
- Mock data scenarios
- API response formats
- Risk calculation logic
- Alert thresholds

## 🌐 Production Deployment

### Deploy to AWS
```bash
# Deploy the complete stack including dashboard
python scripts/deploy.py --environment dev

# Configure dashboard after deployment
python dashboard/configure.py --stack-name supply-chain-intelligence-dev --deploy
```

### Production Features
- **CloudFront CDN**: Global content delivery
- **S3 Static Hosting**: Scalable web hosting
- **API Gateway**: Production API endpoints
- **Real External APIs**: Live weather, news, and market data

## 🔧 Configuration

### Local Configuration
The local server automatically creates `frontend/config.js` with:
```javascript
window.SUPPLY_CHAIN_API_ENDPOINT = 'http://localhost:8000/api/dashboard/data';
window.DASHBOARD_CONFIG = {
    apiEndpoint: 'http://localhost:8000/api/dashboard',
    refreshInterval: 30000,
    autoRefresh: true,
    localMode: true
};
```

### Production Configuration
After AWS deployment, the configuration is automatically updated with:
- Production API Gateway endpoints
- CloudFront distribution URLs
- Optimized refresh intervals
- Production feature flags

## 🐛 Troubleshooting

### Common Issues

**Port 8000 already in use:**
```bash
# Find and kill the process using port 8000
lsof -ti:8000 | xargs kill -9

# Or use a different port by modifying local_server.py
```

**Dashboard not loading:**
1. Check that you're in the `dashboard` directory
2. Ensure Python dependencies are installed: `pip install -r ../requirements.txt`
3. Verify the agent modules are accessible

**API errors:**
1. Check the console for detailed error messages
2. Verify the agent services are working: `python ../examples/test_agent.py --mode services`
3. Check that all required files are present in the `src` directory

**Charts not displaying:**
1. Ensure internet connection for Chart.js CDN
2. Check browser console for JavaScript errors
3. Verify the data format matches Chart.js expectations

### Debug Mode
Add debug logging by modifying `local_server.py`:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## 📱 Browser Compatibility

### Supported Browsers
- Chrome 80+
- Firefox 75+
- Safari 13+
- Edge 80+

### Mobile Support
- Responsive design works on tablets and phones
- Touch-friendly interface
- Optimized for mobile viewing

## 🚀 Performance Tips

### Local Development
- Use Chrome DevTools for performance profiling
- Monitor network requests in the Network tab
- Check console for any JavaScript errors

### Production Optimization
- CloudFront provides global CDN caching
- S3 static hosting scales automatically
- API Gateway handles traffic spikes
- Lambda functions scale on demand

## 🎯 Demo Tips for Hackathon

### Impressive Features to Show
1. **Real-time Updates**: Show the dashboard refreshing with new data
2. **Interactive Charts**: Hover over data points and trends
3. **Action Execution**: Execute a recommendation and show the result
4. **Risk Scenarios**: Demonstrate different risk levels and alerts
5. **Mobile Responsive**: Show the dashboard on different screen sizes

### Demo Script
1. Open dashboard and explain the overview cards
2. Show historical trends in the charts
3. Drill down into supplier performance details
4. Execute an automated action
5. Show news sentiment and alerts
6. Demonstrate mobile responsiveness

This dashboard provides a complete, professional interface that showcases your Supply Chain Intelligence Agent's capabilities perfectly for the hackathon! 🏆