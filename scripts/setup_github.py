#!/usr/bin/env python3
"""
GitHub Repository Setup Script
Helps initialize and configure the Supply Chain Intelligence Agent repository
"""

import os
import sys
import subprocess
import json
from pathlib import Path

def run_command(command, cwd=None):
    """Run a shell command and return the result"""
    try:
        result = subprocess.run(
            command, 
            shell=True, 
            cwd=cwd,
            capture_output=True, 
            text=True, 
            check=True
        )
        return result.stdout.strip()
    except subprocess.CalledProcessError as e:
        print(f"Error running command: {command}")
        print(f"Error: {e.stderr}")
        return None

def check_git_installed():
    """Check if Git is installed"""
    result = run_command("git --version")
    if result:
        print(f"✅ Git is installed: {result}")
        return True
    else:
        print("❌ Git is not installed. Please install Git first.")
        return False

def check_github_cli():
    """Check if GitHub CLI is installed"""
    result = run_command("gh --version")
    if result:
        print(f"✅ GitHub CLI is installed: {result.split()[0]}")
        return True
    else:
        print("⚠️  GitHub CLI not found. You'll need to create the repository manually.")
        return False

def initialize_git_repo():
    """Initialize Git repository if not already initialized"""
    if Path('.git').exists():
        print("✅ Git repository already initialized")
        return True
    
    print("📦 Initializing Git repository...")
    result = run_command("git init")
    if result is not None:
        print("✅ Git repository initialized")
        return True
    else:
        print("❌ Failed to initialize Git repository")
        return False

def create_initial_commit():
    """Create initial commit with all files"""
    print("📝 Creating initial commit...")
    
    # Add all files
    run_command("git add .")
    
    # Create initial commit
    commit_message = "🚀 Initial commit: Supply Chain Intelligence Agent for AWS AI Agent Hackathon"
    result = run_command(f'git commit -m "{commit_message}"')
    
    if result is not None:
        print("✅ Initial commit created")
        return True
    else:
        print("❌ Failed to create initial commit")
        return False

def create_github_repo(repo_name, description, private=False):
    """Create GitHub repository using GitHub CLI"""
    print(f"🌐 Creating GitHub repository: {repo_name}")
    
    visibility = "--private" if private else "--public"
    command = f'gh repo create {repo_name} {visibility} --description "{description}" --source=.'
    
    result = run_command(command)
    if result is not None:
        print(f"✅ GitHub repository created: {repo_name}")
        return True
    else:
        print("❌ Failed to create GitHub repository")
        return False

def setup_remote_origin(repo_url):
    """Set up remote origin"""
    print(f"🔗 Setting up remote origin: {repo_url}")
    
    # Remove existing origin if it exists
    run_command("git remote remove origin")
    
    # Add new origin
    result = run_command(f"git remote add origin {repo_url}")
    if result is not None:
        print("✅ Remote origin configured")
        return True
    else:
        print("❌ Failed to configure remote origin")
        return False

def push_to_github():
    """Push code to GitHub"""
    print("📤 Pushing code to GitHub...")
    
    # Push to main branch
    result = run_command("git push -u origin main")
    if result is not None:
        print("✅ Code pushed to GitHub")
        return True
    else:
        # Try master branch if main fails
        result = run_command("git push -u origin master")
        if result is not None:
            print("✅ Code pushed to GitHub (master branch)")
            return True
        else:
            print("❌ Failed to push code to GitHub")
            return False

def create_github_labels():
    """Create useful GitHub labels for the project"""
    print("🏷️  Creating GitHub labels...")
    
    labels = [
        ("hackathon", "7057ff", "AWS AI Agent Global Hackathon related"),
        ("aws-bedrock", "ff9500", "Amazon Bedrock integration"),
        ("dashboard", "0052cc", "Web dashboard related"),
        ("supply-chain", "008672", "Supply chain functionality"),
        ("enhancement", "84b6eb", "New feature or request"),
        ("bug", "d73a4a", "Something isn't working"),
        ("documentation", "0075ca", "Improvements or additions to documentation"),
        ("good first issue", "7057ff", "Good for newcomers"),
        ("help wanted", "008672", "Extra attention is needed"),
        ("demo", "ff9500", "Demo and presentation related")
    ]
    
    for name, color, description in labels:
        command = f'gh label create "{name}" --color {color} --description "{description}"'
        run_command(command)
    
    print("✅ GitHub labels created")

def create_issue_templates():
    """Create GitHub issue templates"""
    print("📋 Creating GitHub issue templates...")
    
    # Create .github directory
    github_dir = Path('.github')
    github_dir.mkdir(exist_ok=True)
    
    issue_template_dir = github_dir / 'ISSUE_TEMPLATE'
    issue_template_dir.mkdir(exist_ok=True)
    
    # Bug report template
    bug_template = """---
name: Bug report
about: Create a report to help us improve
title: '[BUG] '
labels: bug
assignees: ''
---

**Describe the bug**
A clear and concise description of what the bug is.

**To Reproduce**
Steps to reproduce the behavior:
1. Go to '...'
2. Click on '....'
3. Scroll down to '....'
4. See error

**Expected behavior**
A clear and concise description of what you expected to happen.

**Screenshots**
If applicable, add screenshots to help explain your problem.

**Environment:**
 - OS: [e.g. Windows, macOS, Linux]
 - Python version: [e.g. 3.9]
 - AWS Region: [e.g. us-east-1]
 - Browser (for dashboard issues): [e.g. chrome, safari]

**Additional context**
Add any other context about the problem here.
"""
    
    with open(issue_template_dir / 'bug_report.md', 'w') as f:
        f.write(bug_template)
    
    # Feature request template
    feature_template = """---
name: Feature request
about: Suggest an idea for this project
title: '[FEATURE] '
labels: enhancement
assignees: ''
---

**Is your feature request related to a problem? Please describe.**
A clear and concise description of what the problem is. Ex. I'm always frustrated when [...]

**Describe the solution you'd like**
A clear and concise description of what you want to happen.

**Describe alternatives you've considered**
A clear and concise description of any alternative solutions or features you've considered.

**Additional context**
Add any other context or screenshots about the feature request here.

**Hackathon Impact**
How would this feature improve the hackathon demonstration or business value?
"""
    
    with open(issue_template_dir / 'feature_request.md', 'w') as f:
        f.write(feature_template)
    
    print("✅ GitHub issue templates created")

def create_pull_request_template():
    """Create pull request template"""
    print("🔄 Creating pull request template...")
    
    pr_template = """## Description
Brief description of changes made.

## Type of Change
- [ ] Bug fix (non-breaking change which fixes an issue)
- [ ] New feature (non-breaking change which adds functionality)
- [ ] Breaking change (fix or feature that would cause existing functionality to not work as expected)
- [ ] Documentation update
- [ ] Dashboard improvement
- [ ] Infrastructure change

## Testing
- [ ] I have tested these changes locally
- [ ] I have run the test suite (`python examples/test_agent.py`)
- [ ] I have tested the dashboard functionality
- [ ] I have verified AWS deployment works (if applicable)

## Screenshots (if applicable)
Add screenshots to help explain your changes.

## Checklist
- [ ] My code follows the project's style guidelines
- [ ] I have performed a self-review of my own code
- [ ] I have commented my code, particularly in hard-to-understand areas
- [ ] I have made corresponding changes to the documentation
- [ ] My changes generate no new warnings
- [ ] Any dependent changes have been merged and published

## Hackathon Impact
How do these changes improve the hackathon demonstration or business value?
"""
    
    github_dir = Path('.github')
    with open(github_dir / 'pull_request_template.md', 'w') as f:
        f.write(pr_template)
    
    print("✅ Pull request template created")

def create_github_workflows():
    """Create GitHub Actions workflows"""
    print("⚙️  Creating GitHub Actions workflows...")
    
    workflows_dir = Path('.github/workflows')
    workflows_dir.mkdir(parents=True, exist_ok=True)
    
    # Test workflow
    test_workflow = """name: Test Supply Chain Agent

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: [3.9, 3.10, 3.11]

    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python ${{ matrix.python-version }}
      uses: actions/setup-python@v3
      with:
        python-version: ${{ matrix.python-version }}
    
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -r requirements.txt
    
    - name: Test agent services
      run: |
        python examples/test_agent.py --mode services
    
    - name: Test local agent
      run: |
        python examples/test_agent.py --mode local
    
    - name: Check dashboard server
      run: |
        cd dashboard
        timeout 10s python local_server.py || true
"""
    
    with open(workflows_dir / 'test.yml', 'w') as f:
        f.write(test_workflow)
    
    print("✅ GitHub Actions workflows created")

def update_readme_with_github_info():
    """Update README with GitHub-specific information"""
    print("📝 Updating README with GitHub information...")
    
    github_section = """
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
- **Security Issues**: Email security@yourproject.com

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

- **Live Demo**: [Dashboard URL](https://your-cloudfront-domain.cloudfront.net)
- **API Documentation**: [docs/API.md](docs/API.md)
- **Architecture Guide**: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)
- **Setup Guide**: [SETUP.md](SETUP.md)
"""
    
    # Read current README
    readme_path = Path('README.md')
    if readme_path.exists():
        with open(readme_path, 'r') as f:
            content = f.read()
        
        # Add GitHub section before the last line
        lines = content.split('\n')
        lines.insert(-1, github_section)
        
        with open(readme_path, 'w') as f:
            f.write('\n'.join(lines))
    
    print("✅ README updated with GitHub information")

def main():
    """Main setup function"""
    print("🚀 Supply Chain Intelligence Agent - GitHub Setup")
    print("=" * 60)
    
    # Check prerequisites
    if not check_git_installed():
        return False
    
    has_gh_cli = check_github_cli()
    
    # Get repository information
    repo_name = input("📝 Enter repository name (default: supply-chain-intelligence-agent): ").strip()
    if not repo_name:
        repo_name = "supply-chain-intelligence-agent"
    
    description = input("📝 Enter repository description (default: AI-powered supply chain intelligence agent): ").strip()
    if not description:
        description = "AI-powered supply chain intelligence agent for AWS AI Agent Global Hackathon"
    
    private_repo = input("🔒 Make repository private? (y/N): ").strip().lower() == 'y'
    
    print(f"\n📋 Repository Configuration:")
    print(f"   Name: {repo_name}")
    print(f"   Description: {description}")
    print(f"   Visibility: {'Private' if private_repo else 'Public'}")
    
    confirm = input("\n✅ Proceed with setup? (Y/n): ").strip().lower()
    if confirm == 'n':
        print("❌ Setup cancelled")
        return False
    
    print("\n🔧 Setting up repository...")
    
    # Initialize Git repository
    if not initialize_git_repo():
        return False
    
    # Create GitHub templates and workflows
    create_issue_templates()
    create_pull_request_template()
    create_github_workflows()
    
    # Update README
    update_readme_with_github_info()
    
    # Create initial commit
    if not create_initial_commit():
        return False
    
    # Create GitHub repository if CLI is available
    if has_gh_cli:
        if create_github_repo(repo_name, description, private_repo):
            # Push to GitHub
            if push_to_github():
                create_github_labels()
                print("\n🎉 GitHub repository setup completed successfully!")
                print(f"🌐 Repository URL: https://github.com/{run_command('gh api user --jq .login')}/{repo_name}")
            else:
                print("\n⚠️  Repository created but failed to push code")
        else:
            print("\n❌ Failed to create GitHub repository")
    else:
        print("\n📋 Manual steps required:")
        print("1. Go to https://github.com/new")
        print(f"2. Create a repository named: {repo_name}")
        print(f"3. Set description: {description}")
        print(f"4. Set visibility: {'Private' if private_repo else 'Public'}")
        print("5. Don't initialize with README (we have one)")
        print("6. After creating, run these commands:")
        print(f"   git remote add origin https://github.com/YOUR_USERNAME/{repo_name}.git")
        print("   git push -u origin main")
    
    print("\n💡 Next steps:")
    print("1. Customize the repository settings on GitHub")
    print("2. Add collaborators if needed")
    print("3. Set up branch protection rules")
    print("4. Configure GitHub Pages for documentation")
    print("5. Add repository secrets for AWS deployment")
    
    return True

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)