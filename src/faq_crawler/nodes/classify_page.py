"""Classify Page ノード - LLMでFAQページか判定."""

from loguru import logger

from ..prompts import CLASSIFY_PAGE_PROMPT
from ..schemas import ClassifyPageResponse
from ..state import CrawlState
from ._utils import call_llm, get_text_content


def execute(state: CrawlState) -> dict:
    """LLM で FAQ ページか判定."""
    if not state.current_html:
        return {"is_faq_page": False}

    text_content = get_text_content(state.current_html)
    prompt = CLASSIFY_PAGE_PROMPT.format(html_content=text_content)

    try:
        result = call_llm(prompt, response_model=ClassifyPageResponse)
        is_faq = result.is_faq
    except Exception as e:
        logger.warning(f"FAQ 判定失敗: {e}")
        is_faq = False

    logger.info(f"FAQ ページ判定: {state.current_url} -> {is_faq}")
    return {"is_faq_page": is_faq}
