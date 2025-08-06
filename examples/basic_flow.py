from orac_node.core import Flow, Node

class GreetNode(Node):
    def exec(self, prep_res):
        name = self.params.get("name", "stranger")
        print(f"Hello, {name}!")
        return "next"

class AskNode(Node):
    def exec(self, prep_res):
        answer = input("Do you want to proceed? (yes/no): ").strip().lower()
        return "yes" if answer == "yes" else "no"

class SuccessNode(Node):
    def exec(self, prep_res):
        print("Great! You're moving forward.")
        return "done"

class ExitNode(Node):
    def exec(self, prep_res):
        print("Goodbye!")
        return "done"

if __name__ == "__main__":
    flow = Flow()
    
    greet = flow.start(GreetNode())
    ask = greet >> AskNode()
    ask - "yes" >> SuccessNode()
    ask - "no" >> ExitNode()

    # Run the flow with parameters
    flow.start_node.set_params({"name": "Commander Mayhem"})
    flow.run(shared={})

