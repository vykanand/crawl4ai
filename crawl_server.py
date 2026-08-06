"""Crawl via the local crawl4ai Docker server (http://localhost:11235).

Start the server first with:  docker-up.bat

Usage:
    python crawl_server.py https://example.com
"""
import asyncio
import os
import re
import sys
from pathlib import Path

import httpx

SERVER_URL = "http://localhost:11235"


def load_api_token() -> str:
    token = os.getenv("CRAWL4AI_API_TOKEN")
    if token:
        return token
    env_path = Path(__file__).parent / ".llm.env"
    match = re.search(r"^\s*CRAWL4AI_API_TOKEN\s*=\s*(\S+)", env_path.read_text(), re.M)
    return match.group(1) if match else ""


async def main(url: str) -> None:
    token = load_api_token()
    if not token:
        print("No CRAWL4AI_API_TOKEN found in .llm.env. Run docker-up.bat and check the token.")
        return

    async with httpx.AsyncClient(timeout=90) as client:
        headers = {"Authorization": f"Bearer {token}"}
        r = await client.post(
            f"{SERVER_URL}/crawl",
            headers=headers,
            json={"urls": [url]},
        )
        r.raise_for_status()
        data = r.json()

        result = data["results"][0]
        if not result["success"]:
            print(f"Crawl failed: {result['error_message']}")
            return

        md = result["markdown"]["raw_markdown"]
        print(md[:3000])


if __name__ == "__main__":
    url = sys.argv[1] if len(sys.argv) > 1 else "https://example.com"
    asyncio.run(main(url))
