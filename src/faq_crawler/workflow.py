"""FAQ Crawler ワークフロー定義."""

from langgraph.graph import END, StateGraph

from .routing import QueueRoute
from .nodes import (
    check_queue,
    classify_page,
    extract_faq,
    extract_links,
    fetch_page,
    initialize,
    save_results,
)
from .state import CrawlState


def create_workflow() -> StateGraph:
    """FAQ クローラーのワークフローを作成."""
    workflow = StateGraph(CrawlState)

    # エントリーポイント
    workflow.set_entry_point("initialize")

    # ノードを追加
    workflow.add_node("initialize", initialize)
    workflow.add_node("fetch_page", fetch_page)
    workflow.add_node("extract_links", extract_links)
    workflow.add_node("classify_page", classify_page)
    workflow.add_node("extract_faq", extract_faq)
    workflow.add_node("save_results", save_results)

    # エッジを追加
    workflow.add_edge("initialize", "fetch_page")
    workflow.add_edge("fetch_page", "extract_links")
    workflow.add_edge("extract_links", "classify_page")
    workflow.add_edge("classify_page", "extract_faq")

    # 条件分岐: extract_faq 後に check_queue で判定
    workflow.add_conditional_edges(
        "extract_faq",
        check_queue,
        {
            QueueRoute.CONTINUE: "fetch_page",
            QueueRoute.DONE: "save_results",
        },
    )

    workflow.add_edge("save_results", END)

    return workflow
