# PowerShell Script: Push Legal Metrology System to GitHub
param (
    [string]$RepoUrl = ""
)

Write-Host "=========================================================" -ForegroundColor Cyan
Write-Host "  Pushing Legal Metrology Compliance System to GitHub   " -ForegroundColor Cyan
Write-Host "=========================================================" -ForegroundColor Cyan

$ProjectRoot = Get-Location

# 1. Ensure .gitignore exists
$GitIgnorePath = Join-Path $ProjectRoot ".gitignore"
if (-not (Test-Path $GitIgnorePath)) {
    $GitIgnoreContent = @"
# Node & Frontend dependencies
node_modules/
frontend/node_modules/
frontend/dist/

# Python Virtual Environments & Caches
__pycache__/
*.pyc
venv/
backend/venv/
backend/__pycache__/
backend/.pytest_cache/
backend/legal_metrology.db
backend/uploads/*
!backend/uploads/.gitkeep

# Android Build Outputs (Keep gradle wrapper & config)
frontend/android/.gradle/
frontend/android/build/
frontend/android/app/build/
frontend/android/local.properties

# Operating System & IDE Files
.DS_Store
.idea/
.vscode/
*.log
"@
    Set-Content -Path $GitIgnorePath -Value $GitIgnoreContent
    Write-Host "[OK] Created .gitignore" -ForegroundColor Green
}

# 2. Check Git status / initialize
if (-not (Test-Path (Join-Path $ProjectRoot ".git"))) {
    Write-Host "`n[1/3] Initializing Git Repository..." -ForegroundColor Yellow
    git init
    git branch -M main
} else {
    Write-Host "`n[1/3] Existing Git repository detected." -ForegroundColor Green
}

# 3. Add files and commit
Write-Host "`n[2/3] Staging and Committing Source Code..." -ForegroundColor Yellow
git add .
git commit -m "Initial commit: Legal Metrology (PCR 2011) Compliance System with Android APK & Web Dashboard"

# 4. Handle Remote & Push
Write-Host "`n[3/3] Syncing with GitHub Remote Repository..." -ForegroundColor Yellow

if ([string]::IsNullOrWhiteSpace($RepoUrl)) {
    $ExistingRemote = git remote get-url origin 2>$null
    if ($ExistingRemote) {
        Write-Host "Existing remote origin found: $ExistingRemote" -ForegroundColor Green
        $RepoUrl = $ExistingRemote
    } else {
        Write-Host ""
        Write-Host "Please enter your GitHub repository URL (e.g. https://github.com/USERNAME/legal-metrology-compliance.git):" -ForegroundColor Cyan
        $RepoUrl = Read-Host "GitHub Repo URL"
    }
}

if (-not [string]::IsNullOrWhiteSpace($RepoUrl)) {
    git remote remove origin 2>$null
    git remote add origin $RepoUrl
    Write-Host "Set remote origin to $RepoUrl" -ForegroundColor Green
    
    Write-Host "Pushing to GitHub main branch..." -ForegroundColor Yellow
    git push -u origin main
    
    if ($LASTEXITCODE -eq 0) {
        Write-Host "`n=========================================================" -ForegroundColor Green
        Write-Host "  SUCCESS! Code successfully pushed to GitHub:" -ForegroundColor Green
        Write-Host "  $RepoUrl" -ForegroundColor Green
        Write-Host "=========================================================" -ForegroundColor Green
    } else {
        Write-Host "`n[NOTICE] Push completed or credentials needed. Run: git push -u origin main" -ForegroundColor Yellow
    }
} else {
    Write-Host "`n[INFO] Repository staged and committed locally." -ForegroundColor Yellow
    Write-Host "To push to your GitHub repo anytime, run:" -ForegroundColor Yellow
    Write-Host "  git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git" -ForegroundColor Yellow
    Write-Host "  git push -u origin main" -ForegroundColor Yellow
}
