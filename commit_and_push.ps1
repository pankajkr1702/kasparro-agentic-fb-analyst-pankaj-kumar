# PowerShell script to commit and push all files to GitHub
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Committing and Pushing to GitHub" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Change to project directory
Set-Location "d:\kasparro-agentic-fb-analyst-pankaj-kumar"

# Check git status
Write-Host "Checking git status..." -ForegroundColor Yellow
$status = git status
Write-Host $status
Write-Host ""

# Add all files
Write-Host "Adding all files..." -ForegroundColor Yellow
git add -A
Write-Host "Files added successfully!" -ForegroundColor Green
Write-Host ""

# Show what will be committed
Write-Host "Files staged for commit:" -ForegroundColor Yellow
git status --short
Write-Host ""

# Check if we have any commits
Write-Host "Checking existing commits..." -ForegroundColor Yellow
$commits = git log --oneline -1 2>&1
if ($LASTEXITCODE -ne 0 -or [string]::IsNullOrWhiteSpace($commits)) {
    Write-Host "No commits found. Creating initial commit..." -ForegroundColor Yellow
    git commit -m "Initial commit: Kasparro Agentic FB Analyst Project"
} else {
    Write-Host "Existing commits found:" -ForegroundColor Green
    Write-Host $commits
    Write-Host ""
    Write-Host "Creating new commit..." -ForegroundColor Yellow
    git commit -m "Update: Kasparro Agentic FB Analyst Project"
}

if ($LASTEXITCODE -eq 0) {
    Write-Host "Commit created successfully!" -ForegroundColor Green
} else {
    Write-Host "Commit failed or nothing to commit!" -ForegroundColor Red
    Write-Host "Checking status..." -ForegroundColor Yellow
    git status
}

Write-Host ""
Write-Host "Current commits:" -ForegroundColor Yellow
git log --oneline -3
Write-Host ""

# Push to GitHub
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Pushing to GitHub..." -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Pushing to origin main..." -ForegroundColor Yellow
$pushOutput = git push -u origin main 2>&1
Write-Host $pushOutput

if ($LASTEXITCODE -eq 0) {
    Write-Host ""
    Write-Host "========================================" -ForegroundColor Green
    Write-Host "SUCCESS! Files pushed to GitHub!" -ForegroundColor Green
    Write-Host "========================================" -ForegroundColor Green
    Write-Host "Repository: https://github.com/pankajkr1702/kasparro-agentic-fb-analyst-pankaj-kumar" -ForegroundColor Cyan
} else {
    Write-Host ""
    Write-Host "========================================" -ForegroundColor Red
    Write-Host "PUSH FAILED" -ForegroundColor Red
    Write-Host "========================================" -ForegroundColor Red
    Write-Host ""
    Write-Host "Possible reasons:" -ForegroundColor Yellow
    Write-Host "1. Authentication required - You may need a Personal Access Token"
    Write-Host "2. Network issue"
    Write-Host "3. Repository permissions"
    Write-Host ""
    Write-Host "To create a Personal Access Token:"
    Write-Host "https://github.com/settings/tokens" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Error output:" -ForegroundColor Yellow
    Write-Host $pushOutput
}

Write-Host ""
Write-Host "Press any key to exit..."
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
