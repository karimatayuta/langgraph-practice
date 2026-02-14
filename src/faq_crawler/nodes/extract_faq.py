"""Extract FAQ ノード - LLMでFAQを抽出."""

from loguru import logger

from ..prompts import EXTRACT_FAQ_PROMPT
from ..schemas import ExtractFAQResponse, FAQItem
from ..state import CrawlState
from ._utils import call_llm, get_text_content


def execute(state: CrawlState) -> dict:
    """LLM で FAQ を抽出."""
    if not state.is_faq_page or not state.current_html:
        return {}

    text_content = get_text_content(state.current_html)
    prompt = EXTRACT_FAQ_PROMPT.format(html_content=text_content)

    try:
        result = call_llm(prompt, response_model=ExtractFAQResponse)
        extracted_faqs = result.faqs
    except Exception as e:
        logger.warning(f"FAQ 抽出失敗: {e}")
        extracted_faqs = []

    # FAQItem に source_url を設定
    new_faqs = [
        FAQItem(
            question=faq.question,
            answer=faq.answer,
            source_url=state.current_url,
        )
        for faq in extracted_faqs
    ]

    logger.info(f"FAQ 抽出: {len(new_faqs)} 件")
    return {"faqs": state.faqs + new_faqs}
