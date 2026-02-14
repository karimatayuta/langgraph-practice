"""ワークフローの条件分岐ルーティング定義."""

from enum import StrEnum


class QueueRoute(StrEnum):
    """check_queue ノードの分岐先定義.

    ワークフローの conditional_edges と check_queue ノードで
    共通して使用し、型安全な分岐制御を実現する。
    """

    CONTINUE = "continue"
    DONE = "done"
