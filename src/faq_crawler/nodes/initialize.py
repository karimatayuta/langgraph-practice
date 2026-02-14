"""Initialize ノード - 起点URLをキューにセット."""

from loguru import logger

from ..state import CrawlState


def execute(state: CrawlState) -> dict:
    """起点 URL をキューにセット."""
    logger.info(f"クロール開始: {state.start_url}")
    return {
        "urls_to_crawl": [state.start_url],
        "crawled_urls": [],
        "faqs": [],
    }
