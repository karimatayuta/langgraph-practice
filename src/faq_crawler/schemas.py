"""LLMレスポンス用スキーマ定義."""

from pydantic import BaseModel, Field


class FAQItem(BaseModel):
    """抽出された FAQ アイテム."""

    question: str
    answer: str
    source_url: str = ""


class ClassifyPageResponse(BaseModel):
    """FAQページ判定のレスポンス."""

    is_faq: bool = Field(
        description="FAQページかどうか",
    )


class ExtractFAQResponse(BaseModel):
    """FAQ抽出のレスポンス."""

    faqs: list[FAQItem] = Field(
        default_factory=list,
        description="抽出されたFAQのリスト",
    )
