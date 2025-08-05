# 🐙 GitHub Integration Setup Guide

This guide will help you link your GitHub account to Git and VS Code.

## 🔐 Step 1: Authenticate with GitHub

### Method 1: Using GitHub CLI (Recommended)
```bash
# Login to GitHub via CLI
gh auth login

# Choose:
# - GitHub.com
# - HTTPS
# - Login via web browser
# - Follow the prompts in your browser
```

### Method 2: Using Personal Access Token
```bash
# Generate a token at: https://github.com/settings/tokens
# Then configure Git:
git config --global user.name "Your GitHub Username"
git config --global user.email "your-github-email@example.com"
```

## 🔧 Step 2: Configure Git with GitHub

```bash
# Set your GitHub username and email
git config --global user.name "YourGitHubUsername"
git config --global user.email "your-email@example.com"

# Set default branch to main
git config --global init.defaultBranch main

# Configure credential helper
git config --global credential.helper store
```

## 📁 Step 3: Create and Link Remote Repository

### Option A: Create repository from VS Code
1. Open Command Palette (`Ctrl+Shift+P`)
2. Type "GitHub: Create Repository"
3. Follow the prompts

### Option B: Create repository via GitHub CLI
```bash
# Create a new repository on GitHub
gh repo create sample_project --public --description "My Python project"

# Add remote origin
git remote add origin https://github.com/YourUsername/sample_project.git
```

### Option C: Create repository on GitHub.com
1. Go to https://github.com/new
2. Create repository named "sample_project"
3. Copy the repository URL
4. Add remote:
```bash
git remote add origin https://github.com/YourUsername/sample_project.git
```

## 📤 Step 4: Make Your First Commit and Push

```bash
# Add all files
git add .

# Make initial commit
git commit -m "Initial commit: Python project setup"

# Push to GitHub
git push -u origin main
```

## 🎨 Step 5: VS Code GitHub Integration

### Install VS Code Extensions (Already Done)
- ✅ GitLens - Enhanced Git capabilities
- ✅ GitHub Actions - Workflow support

### VS Code GitHub Features
1. **Source Control Panel** (`Ctrl+Shift+G`)
   - Stage changes with `+` icon
   - Write commit message
   - Click checkmark to commit
   - Click sync icon to push/pull

2. **Command Palette** (`Ctrl+Shift+P`)
   - `Git: Clone` - Clone repositories
   - `Git: Push` - Push changes
   - `Git: Pull` - Pull changes
   - `GitHub: Create Repository` - Create new repo

3. **GitHub Authentication in VS Code**
   - Click on Accounts icon (bottom left)
   - Sign in with GitHub
   - Allow VS Code access

## 🚀 Quick Commands Reference

### Git Commands
```bash
# Check status
git status

# Stage files
git add .
git add filename.py

# Commit changes
git commit -m "Your commit message"

# Push changes
git push

# Pull changes
git pull

# Check remote
git remote -v
```

### GitHub CLI Commands
```bash
# Check authentication
gh auth status

# Create repository
gh repo create repo-name

# Clone repository
gh repo clone username/repo-name

# Open repository in browser
gh repo view --web
```

## 🔑 VS Code Keyboard Shortcuts for Git

- `Ctrl+Shift+G` - Open Source Control
- `Ctrl+K Ctrl+S` - Stage selected changes
- `Ctrl+K Ctrl+U` - Unstage selected changes
- `Ctrl+K Ctrl+C` - Commit staged changes
- `Ctrl+Shift+P` then type `git` - Git commands

## 🎯 Next Steps

1. **Authenticate with GitHub** using `gh auth login`
2. **Update your Git config** with your GitHub credentials
3. **Create a repository** using one of the methods above
4. **Make your first commit** and push to GitHub
5. **Use VS Code's integrated Git features** for future commits

## 🛠️ Troubleshooting

### Authentication Issues
```bash
# Re-authenticate with GitHub CLI
gh auth login --force

# Check if authentication worked
gh auth status
```

### Permission Denied (SSH)
```bash
# Generate SSH key
ssh-keygen -t ed25519 -C "your-email@example.com"

# Add SSH key to ssh-agent
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519

# Add public key to GitHub
cat ~/.ssh/id_ed25519.pub
# Copy and paste to GitHub.com > Settings > SSH Keys
```

### Remote Issues
```bash
# Check current remotes
git remote -v

# Remove incorrect remote
git remote remove origin

# Add correct remote
git remote add origin https://github.com/username/repo.git
```

Happy coding with GitHub! 🎉
