import pytest
import asyncio
from orac_node.core import Node, Flow, AsyncNode, AsyncFlow

class TestNode(Node):
    def exec(self, prep_res):
        return self.params.get("val", 0) + 1

class TestAsyncNode(AsyncNode):
    async def exec_async(self, prep_res):
        await asyncio.sleep(0.01)
        return self.params.get("val", 0) + 2

def test_sync_flow_basic():
    n1 = TestNode()
    n2 = TestNode()
    flow = Flow(start=n1)
    n1.next(n2)
    n1.set_params({"val": 1})
    n2.set_params({"val": 10})
    result = flow.run(shared={})
    assert result == 11  # n2.exec returns 10 + 1 = 11

@pytest.mark.asyncio
async def test_async_flow_basic():
    n1 = TestAsyncNode()
    n2 = TestAsyncNode()
    flow = AsyncFlow(start=n1)
    n1.next(n2)
    n1.set_params({"val": 1})
    n2.set_params({"val": 10})
    result = await flow.run_async(shared={})
    assert result == 12  # n2.exec_async returns 10 + 2 = 12

def test_conditional_transition():
    class DecisionNode(Node):
        def exec(self, prep_res):
            return "go" if self.params.get("go", False) else "stop"

    class EndNode(Node):
        def exec(self, prep_res):
            return "done"

    start = DecisionNode()
    go_node = EndNode()
    stop_node = EndNode()
    flow = Flow(start=start)
    start - "go" >> go_node
    start - "stop" >> stop_node

    start.set_params({"go": True})
    assert flow.run(shared={}) == "done"  # Goes to go_node

    start.set_params({"go": False})
    assert flow.run(shared={}) == "done"  # Goes to stop_node

