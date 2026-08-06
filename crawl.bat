@echo off
if "%1"=="" (
    echo Usage: crawl.bat [url]
    echo Example: crawl.bat https://example.com
    pause
    exit /b 1
)
call .venv\Scripts\activate.bat
python crawl.py %1
