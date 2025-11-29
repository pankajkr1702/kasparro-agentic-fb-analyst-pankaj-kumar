@echo off
echo ============================================================
echo  Committing and Pushing Kasparro Project to GitHub
echo ============================================================
echo.

cd /d "d:\kasparro-agentic-fb-analyst-pankaj-kumar"

echo Step 1: Checking git status...
echo.
git status
echo.
echo.

echo Step 2: Adding all files...
echo.
git add -A
echo.
echo.

echo Step 3: Checking what files are staged...
echo.
git status --short
echo.
echo.

echo Step 4: Creating commit...
echo.
git commit -m "Initial commit: Kasparro Agentic FB Analyst Project"
echo.
echo.

echo Step 5: Verifying commit was created...
echo.
git log --oneline -1
echo.
echo.

echo Step 6: Pushing to GitHub...
echo.
echo NOTE: You may be prompted for GitHub credentials.
echo Use your Personal Access Token (not password) if asked.
echo.
git push -u origin main
echo.
echo.

echo ============================================================
if %ERRORLEVEL% EQU 0 (
    echo SUCCESS! Check your repository:
    echo https://github.com/pankajkr1702/kasparro-agentic-fb-analyst-pankaj-kumar
) else (
    echo PUSH FAILED - See errors above
    echo.
    echo Common issues:
    echo 1. Authentication required - Get a token from:
    echo    https://github.com/settings/tokens
    echo 2. Network connectivity
    echo 3. Repository permissions
)
echo ============================================================
echo.
pause
