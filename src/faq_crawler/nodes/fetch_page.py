"""Fetch Page ノード - ページをHTTPで取得."""

import httpx
from loguru import logger

from ..state import CrawlState


def execute(state: CrawlState) -> dict:
    """キューから URL を取得してページを fetch."""
    if not state.urls_to_crawl:
        return {"current_url": "", "current_html": ""}

    url = state.urls_to_crawl[0]
    remaining_urls = state.urls_to_crawl[1:]

    logger.info(f"ページ取得: {url}")

    try:
        with httpx.Client(timeout=30, follow_redirects=True) as client:
            response = client.get(url)
            response.raise_for_status()
            html = response.text
    except httpx.HTTPError as e:
        logger.warning(f"ページ取得失敗: {url} - {e}")
        html = ""

    return {
        "current_url": url,
        "current_html": html,
        "urls_to_crawl": remaining_urls,
        "crawled_urls": state.crawled_urls + [url],
    }
