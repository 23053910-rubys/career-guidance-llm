# 🚀 GitHub Deployment Instructions

Your project is now ready for GitHub! Here's how to push it:

## Step 1: Create GitHub Repository

1. Go to https://github.com/new
2. Create a new repository named `career-guidance-llm` (or your preferred name)
3. **Do NOT initialize with README, .gitignore, or LICENSE** (we already have these)
4. Copy the repository URL (HTTPS or SSH)

## Step 2: Add Remote and Push

Replace `YOUR_USERNAME` and `YOUR_REPO_NAME` with your actual GitHub username and repository name:

```bash
cd "c:\Users\KIIT0001\Documents\Agentic Ai assignment\carrerguide\carrerguide"

# Add remote repository
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git

# Verify remote
git remote -v

# Push to GitHub
git branch -M main
git push -u origin main
```

## Step 3: Verify

1. Go to your GitHub repository URL
2. Verify all files are uploaded
3. Check that `.env` and `secrets.toml` are NOT visible (protected by .gitignore)
4. Verify `.gitattributes` is present

## Current Git Status

**Repository:** Initialized ✅
**Commits:** 2
- `becac72` - Initial commit with 19 files
- `cf44cb3` - Added .gitattributes for cross-platform compatibility

**Files:** 20 tracked
**Branch:** master (will rename to main on first push)

## After Pushing to GitHub

### For Streamlit Cloud Deployment:

1. Go to https://share.streamlit.io
2. Click "Deploy an app"
3. Connect your GitHub account
4. Select your repository and `capstone_streamlit.py`
5. Click "Deploy"
6. In Settings → Secrets, add:
   ```toml
   GROQ_API_KEY = "your-groq-api-key"
   ```

### For Others Cloning Your Repo:

They'll follow steps in `SETUP.md`:
```bash
git clone https://github.com/YOUR_USERNAME/career-guidance-llm.git
cd career-guidance-llm
cp .env.example .env
# Edit .env with their API key
pip install -r requirements.txt
streamlit run capstone_streamlit.py
```

## Security Checklist

✅ `.env` file NOT in repository (protected by .gitignore)
✅ `.streamlit/secrets.toml` NOT in repository (protected by .gitignore)
✅ `.env.example` included as template
✅ `.streamlit/secrets.example.toml` included as template
✅ `.gitignore` configured properly
✅ `.gitattributes` for cross-platform line endings

## Need Help?

- GitHub Push Issues: https://docs.github.com/en/get-started/using-git/pushing-commits-to-a-remote-repository
- Streamlit Cloud: https://docs.streamlit.io/deploy/streamlit-cloud
- Groq API: https://console.groq.com

You're all set! 🎉
