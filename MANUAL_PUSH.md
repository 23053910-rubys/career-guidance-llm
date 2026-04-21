# MANUAL GITHUB PUSH INSTRUCTIONS

## Quick Reference Commands

```powershell
# 1. First, create your repository on GitHub:
#    Go to: https://github.com/new
#    Name: career-guidance-llm
#    Make it PUBLIC
#    Do NOT initialize with README/gitignore

# 2. Create Personal Access Token:
#    Go to: https://github.com/settings/tokens/new
#    Name: career-guide-upload
#    Select scope: repo (Full control)
#    Generate and COPY the token

# 3. Set up git (if not done already):
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"

# 4. Add GitHub as remote and push:
$token = "your-github-pat-token-here"
$username = "23053910-rubys"
$repo = "career-guidance-llm"

git remote add origin https://${username}:${token}@github.com/${username}/${repo}.git
git branch -M main
git push -u origin main

# 5. Done! Your repository is now on GitHub at:
#    https://github.com/23053910-rubys/career-guidance-llm
```

## Detailed Steps

### Step 1: Create GitHub Repository
1. Go to https://github.com/new
2. Repository name: `career-guidance-llm`
3. Description: `AI-powered career guidance system with LangGraph and RAG`
4. Make it **PUBLIC**
5. DO NOT initialize with README, .gitignore, or LICENSE
6. Click "Create repository"

### Step 2: Create Personal Access Token
1. Go to https://github.com/settings/tokens/new
2. **Token name**: `career-guide-upload`
3. **Expiration**: 30 days (or your preference)
4. **Select scopes**: Check `repo` (Full control of private repositories)
5. Click **"Generate token"**
6. **COPY THE TOKEN** (you'll only see it once!)

### Step 3: Run Push Commands
Copy and paste these commands in PowerShell (replace the values):

```powershell
cd "c:\Users\KIIT0001\Documents\Agentic Ai assignment\carrerguide\carrerguide"

# Set your values
$token = "your_personal_access_token_here"
$username = "23053910-rubys"
$repo_name = "career-guidance-llm"

# Configure remote
git remote add origin "https://${username}:${token}@github.com/${username}/${repo_name}.git"

# Rename branch to main
git branch -M main

# Push to GitHub
git push -u origin main
```

### Step 4: Verify
1. Go to https://github.com/23053910-rubys/career-guidance-llm
2. Verify all files are uploaded
3. Verify `.env` and `secrets.toml` are NOT visible (.gitignore protected them)
4. You're done!

## Optional: Deploy to Streamlit Cloud

After pushing to GitHub:
1. Go to https://share.streamlit.io
2. Click "Deploy an app"
3. Connect GitHub account
4. Select your repository
5. Select app file: `capstone_streamlit.py`
6. Deploy
7. In Settings → Secrets, add:
   ```toml
   GROQ_API_KEY = "your-groq-api-key"
   ```

## Troubleshooting

**"Unauthorized"** error:
- Double-check your Personal Access Token
- Make sure the token has `repo` scope
- Token might be expired (create a new one)

**"Repository not found"**:
- Make sure your GitHub repository exists
- Check username and repository name spelling
- Repository should be PUBLIC for Streamlit Cloud

**"Remote already exists"**:
```powershell
git remote remove origin
# Then retry the git remote add command
```

## Project is Ready!

Your Career Guidance LLM Tutor project has 3 git commits and is ready for GitHub:
- ✅ All secrets removed and protected
- ✅ 21 files tracked
- ✅ Documentation complete
- ✅ Ready for production deployment

Once on GitHub, you can easily deploy to Streamlit Cloud for free hosting!
