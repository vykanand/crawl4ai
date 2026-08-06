"""Basic crawl: fetch a URL and print the page content as clean markdown.

Usage:
    python crawl.py https://example.com
"""
import asyncio
import sys

from crawl4ai import AsyncWebCrawler, BrowserConfig, CrawlerRunConfig


async def main(url: str) -> None:
    browser_config = BrowserConfig(headless=True)
    run_config = CrawlerRunConfig()

    async with AsyncWebCrawler(config=browser_config) as crawler:
        result = await crawler.arun(url=url, config=run_config)
        if not result.success:
            print(f"Crawl failed: {result.error_message}")
            return

        md = result.markdown.raw_markdown
        print(md[:3000])
        print(f"\n--- (page has {len(md)} chars of markdown total) ---")


if __name__ == "__main__":
    url = sys.argv[1] if len(sys.argv) > 1 else "https://example.com"
    asyncio.run(main(url))
