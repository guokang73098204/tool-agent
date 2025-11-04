
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain_core.tools import Tool, tool
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv
import httpx

load_dotenv()

@tool
def calculator(a: float, b: float) -> str:
    """useful for performing basic arithmetic operations"""
    print(f"The tool has been called")
    return f"The sum of {a} and {b} is {a + b}"

@tool
def multiply(a: float, b: float) -> str:
    """useful for performing multiplication"""
    print(f"The tool has been called")
    return f"The product of {a} and {b} is {a * b}"

@tool
def say_hello(name: str) -> str:
    """useful for greeting a user by name"""
    print(f"The tool has been called")
    return f"Hello, {name}!"

def main():
    # Create an httpx client that doesn't verify SSL certificates
    http_client = httpx.Client(verify=False)
    model = ChatOpenAI(temperature=0, http_client=http_client)

    tools = [calculator, multiply, say_hello]
    agent_executor = create_react_agent(
        model=model,
        tools=tools
    )   

    print("Welcome to the Tool Agent. I am your AI assistant Type 'quit' to exit.")
    print("you can ask me to perform calculations or chat with me.")
    while True:
        user_input = input("\nYou: ").strip()
        if user_input.lower() == "quit":
            break
        print("\nAssistant: ", end="")

        for chunk in agent_executor.stream(
            {"messages": [HumanMessage(content=user_input)]}
        ):
            if  "agent" in chunk and "messages" in chunk["agent"]:
                for message in chunk["agent"]["messages"]:
                    print(message.content, end="")
        print()

if __name__ == "__main__":
    main()
