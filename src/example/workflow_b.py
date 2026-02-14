from typing import Annotated
from pydantic import BaseModel
from langgraph.graph import StateGraph
from operator import add

# グラフ内で受け渡しされるステートフルなオブジェクトの宣言
# list[str] には add (追加) を行う
class State(BaseModel):
    value: Annotated[list[str], add]

# value に「node1」を追加する node1
def node1(state: State):
    return {"value": ["1"]}

# value に「node2」を追加する node2
def node2(state: State):
    return {"value": ["2"]}

workflow = StateGraph(State)

workflow.add_node("node1", node1)
workflow.add_node("node2", node2)

workflow.add_edge("node1", "node2")

workflow.set_entry_point("node1")
workflow.set_finish_point("node2")

app = workflow.compile()
app.get_graph().print_ascii()

print(app.invoke(State(value=[]),debug=True))
