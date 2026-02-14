"""Extract Links ノード - HTMLからリンクを抽出."""

from urllib.parse import urljoin, urlparse

from bs4 import BeautifulSoup
from loguru import logger

from ..state import CrawlState


def execute(state: CrawlState) -> dict:
    """HTML からリンクを抽出し、同一ドメインのみキューに追加."""
    if not state.current_html:
        return {}

    soup = BeautifulSoup(state.current_html, "html.parser")
    base_domain = urlparse(state.start_url).netloc

    new_urls = []
    for a_tag in soup.find_all("a", href=True):
        href = a_tag["href"]
        full_url = urljoin(state.current_url, href)
        parsed = urlparse(full_url)

        # 同一ドメインかつ未処理の URL のみ
        if (
            parsed.netloc == base_domain
            and full_url not in state.crawled_urls
            and full_url not in state.urls_to_crawl
            and full_url not in new_urls
            and not parsed.fragment  # アンカーリンクを除外
        ):
            new_urls.append(full_url)

    # 最大ページ数を考慮
    remaining_capacity = state.max_pages - len(state.crawled_urls)
    new_urls = new_urls[:remaining_capacity]

    logger.info(f"新規リンク発見: {len(new_urls)} 件")

    return {"urls_to_crawl": state.urls_to_crawl + new_urls}
