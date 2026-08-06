"""LLM crawl: crawl a page and use an LLM to extract structured data.

Requires an API key. Set it via env var:
    OPENAI_API_KEY=sk-... python crawl_llm.py <url>

Works with any provider crawl4ai supports (OpenAI, Anthropic, Groq, etc.).
"""
import asyncio
import os
import sys

from crawl4ai import AsyncWebCrawler, BrowserConfig, CrawlerRunConfig
from crawl4ai import LLMExtractionStrategy

SCHEMA = {
    "type": "object",
    "properties": {
        "title": {"type": "string", "description": "Page title"},
        "summary": {"type": "string", "description": "2-3 sentence summary of the page"},
        "key_points": {"type": "array", "items": {"type": "string"}, "description": "Key bullet points"},
    },
    "required": ["title", "summary", "key_points"],
}


async def main(url: str) -> None:
    api_key = os.getenv("OPENAI_API_KEY") or os.getenv("GEMINI_API_KEY") or os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        print("No LLM API key found. Set OPENAI_API_KEY (or another provider key).")
        return

    provider = os.getenv("LLM_PROVIDER", "openai/gpt-4o-mini")
    strategy = LLMExtractionStrategy(
        provider=provider,
        api_token=api_key,
        schema=SCHEMA,
        extraction_type="schema",
    )
    run_config = CrawlerRunConfig(extraction_strategy=strategy)
    browser_config = BrowserConfig(headless=True)

    async with AsyncWebCrawler(config=browser_config) as crawler:
        result = await crawler.arun(url=url, config=run_config)
        if not result.success:
            print(f"Crawl failed: {result.error_message}")
            return

        print(result.extracted_content or "No extraction output")


if __name__ == "__main__":
    url = sys.argv[1] if len(sys.argv) > 1 else "https://news.ycombinator.com"
    asyncio.run(main(url))
