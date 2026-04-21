# GitHub Push Script for Career Guidance LLM Tutor

$github_username = "23053910-rubys"
$repo_name = "career-guidance-llm"
$project_path = "c:\Users\KIIT0001\Documents\Agentic Ai assignment\carrerguide\carrerguide"

Write-Host "================================================" -ForegroundColor Cyan
Write-Host "   GitHub Upload: Career Guidance LLM Tutor   " -ForegroundColor Cyan
Write-Host "================================================" -ForegroundColor Cyan
Write-Host ""

# Step 1: Create GitHub Repository
Write-Host "STEP 1: Create GitHub Repository" -ForegroundColor Yellow
Write-Host "─────────────────────────────────────────────" -ForegroundColor Yellow
Write-Host "1. Open: https://github.com/new"
Write-Host "2. Repository name: $repo_name"
Write-Host "3. Make it PUBLIC"
Write-Host "4. DO NOT initialize with README/gitignore"
Write-Host "5. Click 'Create repository'"
Write-Host ""

# Step 2: Create Personal Access Token
Write-Host "STEP 2: Create Personal Access Token" -ForegroundColor Yellow
Write-Host "─────────────────────────────────────────────" -ForegroundColor Yellow
Write-Host "1. Open: https://github.com/settings/tokens/new"
Write-Host "2. Token name: 'career-guide-upload'"
Write-Host "3. Expiration: 30 days"
Write-Host "4. Select scope: repo (Full control)"
Write-Host "5. Generate token and COPY IT"
Write-Host ""

$ready = Read-Host "Have you created the repo and PAT? (yes/no)"
if ($ready -ne "yes") {
    Write-Host "Please complete the steps above first."
    exit
}

Write-Host ""
Write-Host "Enter your GitHub Personal Access Token:" -ForegroundColor Cyan
$token = Read-Host "Paste your token here" -AsSecureString

# Convert to plain text
$plainToken = [System.Runtime.InteropServices.Marshal]::PtrToStringAuto(
    [System.Runtime.InteropServices.Marshal]::SecureStringToCoTaskMemUnicode($token)
)

$repoUrl = "https://$github_username`:$plainToken@github.com/$github_username/$repo_name.git"

Write-Host ""
Write-Host "Pushing to GitHub..." -ForegroundColor Cyan

cd $project_path

try {
    Write-Host "Step 1: Setting remote origin..." -ForegroundColor Yellow
    git remote remove origin -ErrorAction SilentlyContinue
    git remote add origin $repoUrl
    git remote -v

    Write-Host ""
    Write-Host "Step 2: Renaming branch to main..." -ForegroundColor Yellow
    git branch -M main

    Write-Host ""
    Write-Host "Step 3: Pushing to GitHub..." -ForegroundColor Yellow
    git push -u origin main

    Write-Host ""
    Write-Host "================================================" -ForegroundColor Green
    Write-Host "SUCCESS! Project Uploaded!" -ForegroundColor Green
    Write-Host "================================================" -ForegroundColor Green
    Write-Host ""
    Write-Host "Repository URL:" -ForegroundColor Cyan
    Write-Host "https://github.com/$github_username/$repo_name" -ForegroundColor Green
    Write-Host ""
    Write-Host "Next steps:" -ForegroundColor Yellow
    Write-Host "1. Visit your GitHub repository"
    Write-Host "2. Verify all files are there"
    Write-Host "3. Check secrets are hidden (.gitignore works)"
    Write-Host "4. Optional: Deploy to Streamlit Cloud"
    Write-Host ""

    # Clear token
    Remove-Variable plainToken
    Remove-Variable repoUrl
}
catch {
    Write-Host ""
    Write-Host "ERROR: " $_.Exception.Message -ForegroundColor Red
    Write-Host ""
    Write-Host "Troubleshooting:" -ForegroundColor Yellow
    Write-Host "1. Verify Personal Access Token is correct"
    Write-Host "2. Check repository exists on GitHub"
    Write-Host "3. Run: git push -u origin main --verbose"
}
