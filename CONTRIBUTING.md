# Contributing to Supply Chain Intelligence Agent

Thank you for your interest in contributing to the Supply Chain Intelligence Agent! This project was created for the AWS AI Agent Global Hackathon and we welcome contributions from the community.

## 🚀 Getting Started

### Prerequisites
- Python 3.9 or higher
- AWS CLI configured with appropriate permissions
- Git for version control

### Development Setup
1. Fork the repository
2. Clone your fork:
   ```bash
   git clone https://github.com/your-username/supply-chain-intelligence-agent.git
   cd supply-chain-intelligence-agent
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run local tests:
   ```bash
   python examples/test_agent.py --mode local
   ```

## 🛠️ Development Workflow

### Local Development
1. **Test the agent locally:**
   ```bash
   python examples/test_agent.py --mode services
   ```

2. **Run the dashboard locally:**
   ```bash
   cd dashboard
   python local_server.py
   ```

3. **Make your changes** in the appropriate directories:
   - `src/agent/` - Core agent logic
   - `src/agent/services/` - External service integrations
   - `dashboard/` - Web dashboard
   - `infrastructure/` - AWS CloudFormation templates

4. **Test your changes** thoroughly before submitting

### Code Style
- Follow PEP 8 for Python code
- Use meaningful variable and function names
- Add docstrings to all functions and classes
- Include type hints where appropriate

### Commit Messages
Use clear, descriptive commit messages:
- `feat: add new weather risk assessment algorithm`
- `fix: resolve supplier performance calculation bug`
- `docs: update dashboard setup instructions`
- `refactor: improve API response handling`

## 🧪 Testing

### Running Tests
```bash
# Test individual services
python examples/test_agent.py --mode services

# Test the complete agent
python examples/test_agent.py --mode local

# Test API endpoints (requires deployment)
python examples/test_agent.py --mode api --endpoint YOUR_API_URL
```

### Adding Tests
When adding new features:
1. Add test cases to the appropriate test files
2. Ensure all existing tests still pass
3. Test with both mock and real API data
4. Verify dashboard integration works

## 📝 Documentation

### Code Documentation
- Add docstrings to all new functions and classes
- Update existing docstrings when modifying functionality
- Include parameter types and return value descriptions

### User Documentation
- Update README.md for new features
- Add examples to the examples/ directory
- Update SETUP.md for deployment changes
- Update dashboard/README.md for UI changes

## 🔧 Types of Contributions

### 🐛 Bug Fixes
- Fix calculation errors in risk assessments
- Resolve API integration issues
- Fix dashboard display problems
- Improve error handling

### ✨ New Features
- Add new data sources (APIs, databases)
- Implement additional risk factors
- Create new dashboard visualizations
- Add new automated actions

### 📊 Data Sources
- Integrate new external APIs
- Add support for additional suppliers
- Implement new market data sources
- Add geopolitical risk indicators

### 🎨 Dashboard Improvements
- Add new chart types
- Improve mobile responsiveness
- Add new interactive features
- Enhance user experience

### 🏗️ Infrastructure
- Improve AWS resource configurations
- Add new deployment options
- Optimize performance
- Enhance security

## 📋 Pull Request Process

1. **Create a feature branch:**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes** and commit them with clear messages

3. **Test thoroughly:**
   - Run local tests
   - Test dashboard functionality
   - Verify AWS deployment (if applicable)

4. **Update documentation** as needed

5. **Submit a pull request:**
   - Use a clear title and description
   - Reference any related issues
   - Include screenshots for UI changes
   - List any breaking changes

6. **Respond to feedback** and make requested changes

## 🎯 Hackathon Considerations

This project was created for the AWS AI Agent Global Hackathon. When contributing:

### Hackathon Requirements
- Ensure changes maintain AWS AI Agent compliance
- Keep Amazon Bedrock integration functional
- Maintain autonomous agent capabilities
- Preserve real-world business impact

### Demo-Friendly Features
- Prioritize visually impressive features
- Ensure changes work well in demo scenarios
- Add features that showcase AI capabilities
- Maintain dashboard responsiveness

## 🚨 Issue Reporting

### Bug Reports
Include:
- Clear description of the issue
- Steps to reproduce
- Expected vs actual behavior
- Environment details (OS, Python version, AWS region)
- Error messages and logs

### Feature Requests
Include:
- Clear description of the desired feature
- Use case and business value
- Proposed implementation approach
- Any relevant examples or mockups

## 🤝 Community Guidelines

### Be Respectful
- Use inclusive language
- Be constructive in feedback
- Help newcomers get started
- Celebrate others' contributions

### Be Collaborative
- Share knowledge and resources
- Help review pull requests
- Participate in discussions
- Mentor new contributors

### Be Professional
- Follow the code of conduct
- Respect intellectual property
- Give credit where due
- Maintain project quality standards

## 📞 Getting Help

### Documentation
- Check README.md for basic setup
- Review SETUP.md for detailed deployment
- Read dashboard/README.md for UI development

### Community
- Open an issue for bugs or questions
- Start a discussion for feature ideas
- Check existing issues before creating new ones

### Maintainers
- Tag maintainers in issues for urgent matters
- Be patient - this is a volunteer project
- Provide clear context in all communications

## 🏆 Recognition

Contributors will be recognized in:
- README.md contributors section
- Release notes for significant contributions
- Project documentation
- Hackathon submission materials

Thank you for helping make the Supply Chain Intelligence Agent better! 🚀

---

*This project is part of the AWS AI Agent Global Hackathon. All contributions help showcase the power of AI agents in solving real-world supply chain challenges.*