"""Save Results ノード - 結果をJSONに保存."""

import json
import os

from loguru import logger

from ..state import CrawlState


def execute(state: CrawlState) -> dict:
    """結果を JSON に保存."""
    output = {
        "start_url": state.start_url,
        "pages_crawled": len(state.crawled_urls),
        "faqs_extracted": len(state.faqs),
        "faqs": [faq.model_dump() for faq in state.faqs],
    }

    output_path = "output/faqs.json"
    os.makedirs("output", exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

    logger.info(f"結果を保存: {output_path} ({len(state.faqs)} FAQ)")
    return {}
