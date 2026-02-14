"""FAQ Crawler の State 定義."""

from pydantic import BaseModel, Field

from .schemas import FAQItem


class CrawlState(BaseModel):
    """クローラーの状態."""

    start_url: str = Field(description="起点 URL")
    max_depth: int = Field(default=2, description="クロール深度")
    max_pages: int = Field(default=50, description="最大ページ数")

    urls_to_crawl: list[str] = Field(default_factory=list, description="未処理 URL")
    crawled_urls: list[str] = Field(default_factory=list, description="処理済み URL")

    current_url: str = Field(default="", description="現在処理中の URL")
    current_html: str = Field(default="", description="現在のページ HTML")
    is_faq_page: bool = Field(default=False, description="現在のページが FAQ か")

    faqs: list[FAQItem] = Field(default_factory=list, description="抽出した FAQ")
