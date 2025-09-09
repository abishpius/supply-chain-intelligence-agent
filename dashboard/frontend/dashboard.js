// Supply Chain Intelligence Dashboard JavaScript

class SupplyChainDashboard {
    constructor() {
        this.apiEndpoint = this.getApiEndpoint();
        this.refreshInterval = 300000; // 5 minutes
        this.charts = {};
        this.lastData = null;
        
        this.init();
    }
    
    getApiEndpoint() {
        // Try to get from environment or use default
        const endpoint = window.SUPPLY_CHAIN_API_ENDPOINT || 
                        localStorage.getItem('supply_chain_api_endpoint') ||
                        'https://your-api-gateway-url/dev/supply-chain';
        return endpoint;
    }
    
    init() {
        this.setupEventListeners();
        this.initializeCharts();
        this.loadDashboard();
        this.startAutoRefresh();
        
        // Check if API endpoint is configured
        if (this.apiEndpoint.includes('your-api-gateway-url')) {
            this.showAlert('Please configure your API endpoint in the dashboard settings', 'warning');
        }
    }
    
    setupEventListeners() {
        // Refresh button
        document.getElementById('refreshBtn').addEventListener('click', () => {
            this.loadDashboard();
        });
        
        // Modal controls
        document.getElementById('closeModal').addEventListener('click', () => {
            this.hideModal();
        });
        
        document.getElementById('cancelAction').addEventListener('click', () => {
            this.hideModal();
        });
        
        document.getElementById('confirmAction').addEventListener('click', () => {
            this.executeAction();
        });
        
        // Alert dismiss
        document.getElementById('dismissAlert').addEventListener('click', () => {
            this.hideAlert();
        });
        
        // Keyboard shortcuts
        document.addEventListener('keydown', (e) => {
            if (e.key === 'Escape') {
                this.hideModal();
                this.hideAlert();
            } else if (e.key === 'F5' || (e.ctrlKey && e.key === 'r')) {
                e.preventDefault();
                this.loadDashboard();
            }
        });
    }
    
    async loadDashboard() {
        try {
            this.showLoading();
            
            // Load supply chain analysis
            const analysisData = await this.fetchAnalysisData();
            
            if (analysisData) {
                this.lastData = analysisData;
                this.updateRiskOverview(analysisData);
                this.updateCharts(analysisData);
                this.updateSupplierPerformance(analysisData);
                this.updateRecentActions(analysisData);
                this.updateRecommendations(analysisData);
                this.updateNews(analysisData);
                this.updateLocationStatus(analysisData);
                this.updateLastUpdated();
            }
            
        } catch (error) {
            console.error('Dashboard load error:', error);
            this.showAlert('Failed to load dashboard data. Using demo data.', 'warning');
            this.loadDemoData();
        } finally {
            this.hideLoading();
        }
    }
    
    async fetchAnalysisData() {
        const response = await fetch(this.apiEndpoint, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                request_type: 'analyze',
                locations: ['Shanghai', 'Rotterdam', 'Los Angeles', 'Hamburg', 'Singapore'],
                current_inventory: this.getSampleInventory(),
                demand_forecast: this.getSampleDemandForecast()
            })
        });
        
        if (!response.ok) {
            throw new Error(`HTTP ${response.status}: ${response.statusText}`);
        }
        
        const data = await response.json();
        return data.analysis_results || data;
    }
    
    getSampleInventory() {
        return {
            electronics_components: {
                microprocessors: { stock: 1500, reorder_point: 500 },
                memory_modules: { stock: 3000, reorder_point: 1000 },
                sensors: { stock: 800, reorder_point: 300 }
            },
            raw_materials: {
                steel: { stock: 50000, unit: 'kg', reorder_point: 15000 },
                aluminum: { stock: 25000, unit: 'kg', reorder_point: 8000 },
                copper: { stock: 12000, unit: 'kg', reorder_point: 4000 }
            }
        };
    }
    
    getSampleDemandForecast() {
        return {
            next_30_days: {
                electronics_components: 2000,
                raw_materials: 35000
            },
            next_90_days: {
                electronics_components: 7500,
                raw_materials: 120000
            }
        };
    }
    
    updateRiskOverview(data) {
        // Overall Risk
        const overallRisk = data.overall_risk_level || 'Medium';
        const overallRiskEl = document.getElementById('overallRiskLevel');
        overallRiskEl.textContent = overallRisk;
        overallRiskEl.className = `risk-level ${overallRisk.toLowerCase()}`;
        
        // Weather Risk
        const weatherRisk = data.weather_risks?.overall_risk_level || 'Low';
        const weatherRiskEl = document.getElementById('weatherRiskLevel');
        weatherRiskEl.textContent = weatherRisk;
        weatherRiskEl.className = `risk-level ${weatherRisk.toLowerCase()}`;
        
        const weatherDetails = data.weather_risks?.severe_weather_alerts?.length || 0;
        document.getElementById('weatherRiskDetails').textContent = 
            `${weatherDetails} active weather alerts`;
        
        // Supplier Risk
        const supplierRisk = data.supplier_performance?.overall_supply_health || 'Good';
        const supplierRiskLevel = supplierRisk === 'Good' ? 'Low' : 
                                 supplierRisk === 'Concerning' ? 'Medium' : 'High';
        const supplierRiskEl = document.getElementById('supplierRiskLevel');
        supplierRiskEl.textContent = supplierRiskLevel;
        supplierRiskEl.className = `risk-level ${supplierRiskLevel.toLowerCase()}`;
        
        document.getElementById('supplierRiskDetails').textContent = 
            `Supply chain health: ${supplierRisk}`;
        
        // Market Risk
        const marketRisk = data.market_conditions?.supply_chain_impact || 'Medium';
        const marketRiskEl = document.getElementById('marketRiskLevel');
        marketRiskEl.textContent = marketRisk;
        marketRiskEl.className = `risk-level ${marketRisk.toLowerCase()}`;
        
        document.getElementById('marketRiskDetails').textContent = 
            `Market volatility: ${data.market_conditions?.market_volatility || 'Medium'}`;
    }
    
    initializeCharts() {
        // Risk Trend Chart
        const riskCtx = document.getElementById('riskTrendChart').getContext('2d');
        this.charts.riskTrend = new Chart(riskCtx, {
            type: 'line',
            data: {
                labels: this.getLast7Days(),
                datasets: [{
                    label: 'Overall Risk',
                    data: [2, 3, 2, 4, 3, 2, 3],
                    borderColor: '#ef4444',
                    backgroundColor: 'rgba(239, 68, 68, 0.1)',
                    tension: 0.4
                }, {
                    label: 'Weather Risk',
                    data: [1, 2, 1, 3, 2, 1, 2],
                    borderColor: '#3b82f6',
                    backgroundColor: 'rgba(59, 130, 246, 0.1)',
                    tension: 0.4
                }, {
                    label: 'Supplier Risk',
                    data: [2, 2, 3, 2, 3, 2, 2],
                    borderColor: '#10b981',
                    backgroundColor: 'rgba(16, 185, 129, 0.1)',
                    tension: 0.4
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                scales: {
                    y: {
                        beginAtZero: true,
                        max: 5,
                        ticks: {
                            callback: function(value) {
                                const levels = ['', 'Very Low', 'Low', 'Medium', 'High', 'Critical'];
                                return levels[value] || value;
                            }
                        }
                    }
                },
                plugins: {
                    legend: {
                        position: 'top'
                    }
                }
            }
        });
        
        // Commodity Chart
        const commodityCtx = document.getElementById('commodityChart').getContext('2d');
        this.charts.commodity = new Chart(commodityCtx, {
            type: 'bar',
            data: {
                labels: ['Oil', 'Steel', 'Copper', 'Aluminum', 'Gas'],
                datasets: [{
                    label: 'Price Change (%)',
                    data: [2.5, -1.2, 3.8, 0.5, -2.1],
                    backgroundColor: [
                        '#10b981',
                        '#ef4444',
                        '#10b981',
                        '#10b981',
                        '#ef4444'
                    ]
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                scales: {
                    y: {
                        beginAtZero: true
                    }
                },
                plugins: {
                    legend: {
                        display: false
                    }
                }
            }
        });
    }
    
    updateCharts(data) {
        // Update risk trend chart with real data if available
        if (data.historical_risk_data) {
            this.charts.riskTrend.data.datasets[0].data = data.historical_risk_data.overall;
            this.charts.riskTrend.data.datasets[1].data = data.historical_risk_data.weather;
            this.charts.riskTrend.data.datasets[2].data = data.historical_risk_data.supplier;
            this.charts.riskTrend.update();
        }
        
        // Update commodity chart
        if (data.market_conditions?.commodity_prices) {
            const commodities = data.market_conditions.commodity_prices;
            const trends = data.market_conditions.price_trends;
            
            const labels = Object.keys(commodities);
            const changes = labels.map(commodity => {
                const trend = trends[commodity];
                return trend?.price_change_30d || 0;
            });
            
            this.charts.commodity.data.labels = labels.map(l => l.charAt(0).toUpperCase() + l.slice(1));
            this.charts.commodity.data.datasets[0].data = changes;
            this.charts.commodity.data.datasets[0].backgroundColor = changes.map(change => 
                change > 0 ? '#10b981' : change < 0 ? '#ef4444' : '#64748b'
            );
            this.charts.commodity.update();
        }
    }
    
    updateSupplierPerformance(data) {
        const supplierGrid = document.getElementById('supplierGrid');
        supplierGrid.innerHTML = '';
        
        const suppliers = data.supplier_performance?.supplier_scores || {};
        
        Object.entries(suppliers).forEach(([supplierId, scoreData]) => {
            const supplierCard = document.createElement('div');
            supplierCard.className = 'supplier-card';
            
            // Get supplier details (mock data for demo)
            const supplierDetails = this.getSupplierDetails(supplierId);
            
            supplierCard.innerHTML = `
                <div class="supplier-name">${supplierDetails.name}</div>
                <div class="supplier-score grade-${scoreData.grade?.toLowerCase() || 'b'}">
                    ${scoreData.overall_score || 85}
                </div>
                <div class="supplier-location">${supplierDetails.location}</div>
            `;
            
            supplierGrid.appendChild(supplierCard);
        });
    }
    
    getSupplierDetails(supplierId) {
        const supplierMap = {
            'SUPP001': { name: 'Global Manufacturing Corp', location: 'Shanghai, China' },
            'SUPP002': { name: 'European Steel Solutions', location: 'Rotterdam, Netherlands' },
            'SUPP003': { name: 'Pacific Logistics Partners', location: 'Los Angeles, USA' }
        };
        
        return supplierMap[supplierId] || { name: supplierId, location: 'Unknown' };
    }
    
    updateRecentActions(data) {
        const actionsList = document.getElementById('recentActions');
        actionsList.innerHTML = '';
        
        const actions = data.recent_actions || this.getMockActions();
        
        actions.forEach(action => {
            const actionItem = document.createElement('div');
            actionItem.className = `action-item ${action.status || 'pending'}`;
            
            actionItem.innerHTML = `
                <div class="action-header">
                    <div class="action-type">${action.type || 'Unknown Action'}</div>
                    <div class="action-status ${action.status || 'pending'}">${action.status || 'Pending'}</div>
                </div>
                <div class="action-description">${action.description || 'No description available'}</div>
            `;
            
            actionsList.appendChild(actionItem);
        });
    }
    
    getMockActions() {
        return [
            {
                type: 'Increase Order',
                description: 'Increased steel order by 15% due to price volatility forecast',
                status: 'executed',
                timestamp: new Date(Date.now() - 3600000).toISOString()
            },
            {
                type: 'Switch Supplier',
                description: 'Switched electronics supplier due to delivery delays',
                status: 'pending',
                timestamp: new Date(Date.now() - 1800000).toISOString()
            },
            {
                type: 'Expedite Shipment',
                description: 'Expedited critical components shipment from Shanghai',
                status: 'executed',
                timestamp: new Date(Date.now() - 7200000).toISOString()
            }
        ];
    }
    
    updateRecommendations(data) {
        const recommendationsList = document.getElementById('recommendations');
        recommendationsList.innerHTML = '';
        
        const recommendations = data.recommendations || this.getMockRecommendations();
        
        recommendations.forEach(recommendation => {
            const recItem = document.createElement('div');
            recItem.className = 'recommendation-item';
            
            recItem.innerHTML = `
                <div class="action-header">
                    <div class="action-type">${recommendation.category || 'General'}</div>
                    <button class="btn btn-primary btn-sm" onclick="dashboard.executeRecommendation('${recommendation.id}')">
                        Execute
                    </button>
                </div>
                <div class="action-description">${recommendation.description}</div>
            `;
            
            recommendationsList.appendChild(recItem);
        });
    }
    
    getMockRecommendations() {
        return [
            {
                id: 'rec1',
                category: 'Inventory',
                description: 'Consider increasing safety stock for microprocessors by 20% due to supply chain disruptions in Asia',
                priority: 'High'
            },
            {
                id: 'rec2',
                category: 'Supplier',
                description: 'Evaluate alternative suppliers for steel to reduce dependency on single source',
                priority: 'Medium'
            },
            {
                id: 'rec3',
                category: 'Logistics',
                description: 'Switch to air freight for critical components due to port congestion',
                priority: 'High'
            }
        ];
    }
    
    updateNews(data) {
        const newsSentiment = data.news_sentiment || this.getMockNewsSentiment();
        
        // Update sentiment indicator
        const sentimentIndicator = document.getElementById('sentimentIndicator');
        const sentimentText = document.getElementById('sentimentText');
        
        const sentiment = newsSentiment.overall_sentiment || 'Neutral';
        sentimentIndicator.className = `sentiment-indicator ${sentiment.toLowerCase()}`;
        sentimentIndicator.textContent = sentiment.charAt(0);
        sentimentText.textContent = `Overall sentiment: ${sentiment} (${newsSentiment.sentiment_score || 0})`;
        
        // Update news list
        const newsList = document.getElementById('newsList');
        newsList.innerHTML = '';
        
        const newsItems = newsSentiment.sample_articles || this.getMockNews();
        
        newsItems.forEach(item => {
            const newsItem = document.createElement('div');
            newsItem.className = 'news-item';
            
            newsItem.innerHTML = `
                <div class="news-title">${item.title}</div>
                <div class="news-description">${item.description || ''}</div>
                <div class="news-meta">
                    <span>${item.source || 'Unknown Source'}</span>
                    <span>${this.formatDate(item.publishedAt || new Date())}</span>
                </div>
            `;
            
            newsList.appendChild(newsItem);
        });
    }
    
    getMockNewsSentiment() {
        return {
            overall_sentiment: 'Negative',
            sentiment_score: -0.3,
            sample_articles: this.getMockNews()
        };
    }
    
    getMockNews() {
        return [
            {
                title: 'Port Congestion Affects Global Supply Chains',
                description: 'Major shipping delays reported at key ports worldwide',
                source: 'Supply Chain News',
                publishedAt: new Date(Date.now() - 86400000)
            },
            {
                title: 'Steel Prices Rise Amid Raw Material Shortages',
                description: 'Manufacturing costs expected to increase significantly',
                source: 'Industry Today',
                publishedAt: new Date(Date.now() - 172800000)
            },
            {
                title: 'New Trade Agreement Improves Logistics Efficiency',
                description: 'Recent deal expected to reduce shipping times',
                source: 'Economic Times',
                publishedAt: new Date(Date.now() - 259200000)
            }
        ];
    }
    
    updateLocationStatus(data) {
        const locationGrid = document.getElementById('locationGrid');
        locationGrid.innerHTML = '';
        
        const locations = ['Shanghai', 'Rotterdam', 'Los Angeles', 'Hamburg', 'Singapore'];
        
        locations.forEach(location => {
            const locationCard = document.createElement('div');
            locationCard.className = 'location-card';
            
            // Determine status based on risk data
            const status = this.getLocationStatus(location, data);
            
            locationCard.innerHTML = `
                <div class="location-name">${location}</div>
                <div class="location-status ${status.class}">${status.text}</div>
            `;
            
            locationGrid.appendChild(locationCard);
        });
    }
    
    getLocationStatus(location, data) {
        // Mock status logic - in real implementation, this would use actual data
        const statuses = ['operational', 'warning', 'critical'];
        const texts = ['Operational', 'Warning', 'Critical'];
        
        const riskLevel = data.weather_risks?.location_risks?.find(l => 
            l.location === location)?.risk_level || 'Low';
        
        if (riskLevel === 'High') {
            return { class: 'critical', text: 'Critical' };
        } else if (riskLevel === 'Medium') {
            return { class: 'warning', text: 'Warning' };
        } else {
            return { class: 'operational', text: 'Operational' };
        }
    }
    
    executeRecommendation(recommendationId) {
        const recommendation = this.getMockRecommendations().find(r => r.id === recommendationId);
        if (recommendation) {
            this.showActionModal(recommendation);
        }
    }
    
    showActionModal(action) {
        document.getElementById('actionDescription').textContent = action.description;
        document.getElementById('actionModal').classList.remove('hidden');
        this.currentAction = action;
    }
    
    hideModal() {
        document.getElementById('actionModal').classList.add('hidden');
        this.currentAction = null;
    }
    
    async executeAction() {
        if (!this.currentAction) return;
        
        try {
            // In real implementation, this would call the API
            console.log('Executing action:', this.currentAction);
            
            this.showAlert(`Action "${this.currentAction.category}" executed successfully!`, 'success');
            this.hideModal();
            
            // Refresh dashboard to show updated actions
            setTimeout(() => this.loadDashboard(), 1000);
            
        } catch (error) {
            console.error('Action execution error:', error);
            this.showAlert('Failed to execute action. Please try again.', 'danger');
        }
    }
    
    showAlert(message, type = 'info') {
        const alertBanner = document.getElementById('alertBanner');
        const alertMessage = document.getElementById('alertMessage');
        
        alertMessage.textContent = message;
        alertBanner.className = `alert-banner ${type}`;
        alertBanner.classList.remove('hidden');
        
        // Auto-hide after 5 seconds
        setTimeout(() => this.hideAlert(), 5000);
    }
    
    hideAlert() {
        document.getElementById('alertBanner').classList.add('hidden');
    }
    
    showLoading() {
        const refreshBtn = document.getElementById('refreshBtn');
        refreshBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Loading...';
        refreshBtn.disabled = true;
    }
    
    hideLoading() {
        const refreshBtn = document.getElementById('refreshBtn');
        refreshBtn.innerHTML = '<i class="fas fa-sync-alt"></i> Refresh';
        refreshBtn.disabled = false;
    }
    
    updateLastUpdated() {
        document.getElementById('lastUpdated').textContent = new Date().toLocaleString();
    }
    
    startAutoRefresh() {
        setInterval(() => {
            this.loadDashboard();
        }, this.refreshInterval);
    }
    
    getLast7Days() {
        const days = [];
        for (let i = 6; i >= 0; i--) {
            const date = new Date();
            date.setDate(date.getDate() - i);
            days.push(date.toLocaleDateString('en-US', { month: 'short', day: 'numeric' }));
        }
        return days;
    }
    
    formatDate(date) {
        return new Date(date).toLocaleDateString('en-US', {
            month: 'short',
            day: 'numeric',
            hour: '2-digit',
            minute: '2-digit'
        });
    }
    
    loadDemoData() {
        // Load demo data when API is not available
        const demoData = {
            overall_risk_level: 'Medium',
            weather_risks: {
                overall_risk_level: 'Low',
                severe_weather_alerts: []
            },
            supplier_performance: {
                overall_supply_health: 'Good',
                supplier_scores: {
                    'SUPP001': { overall_score: 92, grade: 'A' },
                    'SUPP002': { overall_score: 88, grade: 'B' },
                    'SUPP003': { overall_score: 76, grade: 'C' }
                }
            },
            market_conditions: {
                supply_chain_impact: 'Medium',
                market_volatility: 'Medium'
            },
            news_sentiment: this.getMockNewsSentiment()
        };
        
        this.updateRiskOverview(demoData);
        this.updateSupplierPerformance(demoData);
        this.updateRecentActions(demoData);
        this.updateRecommendations(demoData);
        this.updateNews(demoData);
        this.updateLocationStatus(demoData);
        this.updateLastUpdated();
    }
}

// Initialize dashboard when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    window.dashboard = new SupplyChainDashboard();
});

// Configuration helper
function configureApiEndpoint() {
    const endpoint = prompt('Enter your Supply Chain API endpoint:', window.dashboard?.apiEndpoint || '');
    if (endpoint) {
        localStorage.setItem('supply_chain_api_endpoint', endpoint);
        window.dashboard.apiEndpoint = endpoint;
        window.dashboard.loadDashboard();
    }
}