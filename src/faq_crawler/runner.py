"""FAQ Crawler 実行ロジック."""

from .state import CrawlState
from .workflow import create_workflow


def run_crawler(start_url: str, max_depth: int = 2, max_pages: int = 50) -> None:
    """FAQ クローラーを実行."""
    workflow = create_workflow()
    app = workflow.compile()

    # グラフを表示
    print("\n=== FAQ Crawler Workflow ===")
    app.get_graph().print_ascii()
    print()

    # 実行
    initial_state = CrawlState(
        start_url=start_url,
        max_depth=max_depth,
        max_pages=max_pages,
    )

    # result = app.invoke(initial_state)
    for event in app.stream(initial_state, stream_mode="values"):
        print(f"\n--- State Snapshot ---")
        for key, value in event.items():
            if isinstance(value, list):
                print(f"{key}: [{len(value)} items]")
            elif isinstance(value, str) and len(value) > 100:
                print(f"{key}: {value[:100]}...")
            else:
                print(f"{key}: {value}")
    # print("\n=== 完了 ===")
    # print(f"クロールページ数: {len(result['crawled_urls'])}")
    # print(f"抽出 FAQ 数: {len(result['faqs'])}")


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Usage: python -m src.faq_crawler.runner <URL>")
        sys.exit(1)

    run_crawler(sys.argv[1], max_pages=10)

# if __name__ == "__main__":
#     run_crawler(
#         start_url="",
#     )
