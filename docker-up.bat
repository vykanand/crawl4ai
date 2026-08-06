@echo off
echo Starting crawl4ai Docker server on http://localhost:11235 ...
docker compose up -d
echo.
echo Health:    http://localhost:11235/health
echo API docs:  http://localhost:11235/docs   (needs Bearer token from .llm.env)
echo.
echo Try in Python:  .venv\Scripts\python crawl_server.py https://example.com
pause
