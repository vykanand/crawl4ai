"""Structured crawl: extract specific data from a page without an LLM,
using CSS selectors defined in a JSON schema.

Usage:
    python crawl_structured.py <url>
"""
import asyncio
import sys

from crawl4ai import AsyncWebCrawler, BrowserConfig, CrawlerRunConfig
from crawl4ai import JsonCssExtractionStrategy

SCHEMA = {
    "name": "Headings",
    "baseSelector": "body",
    "fields": [
        {"name": "title", "selector": "h1", "type": "text"},
        {"name": "headings", "selector": "h2", "type": "text", "multiple": True},
    ],
}


async def main(url: str) -> None:
    strategy = JsonCssExtractionStrategy(schema=SCHEMA)
    run_config = CrawlerRunConfig(extraction_strategy=strategy)
    browser_config = BrowserConfig(headless=True)

    async with AsyncWebCrawler(config=browser_config) as crawler:
        result = await crawler.arun(url=url, config=run_config)
        if not result.success:
            print(f"Crawl failed: {result.error_message}")
            return

        print(result.extracted_content or "No structured data found")


if __name__ == "__main__":
    url = sys.argv[1] if len(sys.argv) > 1 else "https://example.com"
    asyncio.run(main(url))
