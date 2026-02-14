from pydantic import BaseModel
from langgraph.graph import StateGraph

# グラフ内で受け渡しされるステートフルなオブジェクトの宣言
class State(BaseModel):
    value: str

# value を 1 にする node1
def node1(state: State):
    return {"value": "1"}

# value を 2 にする node2
def node2(state: State):
    return {"value": "2"}

# ステートフルなグラフの初期化
workflow = StateGraph(State)

# グラフにノードを追加
workflow.add_node("node1", node1)
workflow.add_node("node2", node2)

# グラフにエッジを追加: 処理は node1 から node2 に進む
workflow.add_edge("node1", "node2")

# node1 から始まる
workflow.set_entry_point("node1")

# node2 で終わる
workflow.set_finish_point("node2")

# グラフをコンパイル
app = workflow.compile()

# グラフをアスキーアートで表示
app.get_graph().print_ascii()

# グラフを実行、引数は値の初期値
print(app.invoke(State(value="0"),debug=True))
