"""Check Queue ノード - キューの状態を確認し条件分岐."""

from ..routing import QueueRoute
from ..state import CrawlState


def execute(state: CrawlState) -> QueueRoute:
    """キューの状態を確認し、次のノードを決定."""
    if state.urls_to_crawl and len(state.crawled_urls) < state.max_pages:
        return QueueRoute.CONTINUE
    return QueueRoute.DONE
