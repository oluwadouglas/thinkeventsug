# GitHub Setup Guide for Think Events Uganda

## Prerequisites
1. Install [Git](https://git-scm.com/downloads) if you haven't already
2. Create a GitHub account at [github.com](https://github.com)

## Steps to Push to GitHub

### 1. Initialize Git Repository
```bash
git init
```

### 2. Add and Commit Your Files
```bash
# Stage all files
git add .

# Make initial commit
git commit -m "Initial commit"
```

### 3. Create a New Repository on GitHub
1. Go to [GitHub](https://github.com/new)
2. Enter repository name (e.g., `thinkevents-uganda`)
3. Choose Public or Private
4. **Do not** initialize with README, .gitignore, or license
5. Click "Create repository"

### 4. Connect and Push to GitHub
```bash
# Add the remote repository (replace with your GitHub username and repo name)
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY-NAME.git

# Rename the default branch to main
git branch -M main

# Push your code to GitHub
git push -u origin main
```

## Recommended Branching Strategy

### Main Branches
- `main`: Production-ready code
- `develop`: Development branch (create from main)

### Feature Branches
```bash
# Create a new feature branch
git checkout -b feature/your-feature-name

# After making changes
git add .
git commit -m "Add your feature"

git push origin feature/your-feature-name
```

## Best Practices
1. **Branch Naming**:
   - `feature/` for new features
   - `bugfix/` for bug fixes
   - `hotfix/` for critical production fixes

2. **Commit Messages**:
   - Start with a verb (Add, Fix, Update, Remove, etc.)
   - Keep it short (50 chars or less) for the subject line
   - Add more details in the body if needed

3. **.gitignore**:
   - We've already set up a `.gitignore` file to exclude unnecessary files
   - Never commit sensitive data (API keys, passwords, etc.)

## Next Steps
1. Set up GitHub Actions for CI/CD if needed
2. Configure branch protection rules in GitHub repository settings
3. Add collaborators if working in a team

## Troubleshooting
- If you get authentication errors, set up SSH keys or use a personal access token
- If you have large files, consider using Git LFS (Large File Storage)

## Need Help?
- [GitHub Docs](https://docs.github.com)
- [Git Handbook](https://guides.github.com/introduction/git-handbook/)
- [Git Cheat Sheet](https://education.github.com/git-cheat-sheet-education.pdf)
