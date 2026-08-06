@echo off
echo ============================================
echo  crawl4ai - one-time setup
echo ============================================
echo.
if not exist ".venv" (
    echo Creating Python virtual environment...
    python -m venv .venv
    if errorlevel 1 goto :error
)
echo Installing crawl4ai (this may take a few minutes)...
call .venv\Scripts\activate.bat
python -m pip install --upgrade pip >nul
pip install -r requirements.txt
if errorlevel 1 goto :error
echo.
echo Installing Playwright browser (Chromium)...
crawl4ai-setup
if errorlevel 1 goto :error
echo.
echo Done. Try:  crawl.bat https://example.com
goto :end
:error
echo.
echo Setup FAILED. See messages above.
:end
pause
