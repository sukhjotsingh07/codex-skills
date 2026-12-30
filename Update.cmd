@echo off
cd /d "%~dp0"
set GIT_TERMINAL_PROMPT=0
set GCM_INTERACTIVE=never
git status --porcelain >nul || exit /b 1
for /f "delims=" %%i in ('git status --porcelain') do exit /b 2
git pull --ff-only origin main
