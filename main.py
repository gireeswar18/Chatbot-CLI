from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.tools import tool
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv

load_dotenv()

@tool
def calculator(a: float, b: float) -> str:
    """This is a calculator"""

    print("Using the tool...")

    return f"The sum of {a} + {b} is {a + b}"

def main():
    model = ChatGoogleGenerativeAI(
        model="gemini-1.5-flash",
        temperature=0
    )
    
    tools = [calculator]
    agent_executor = create_react_agent(model, tools)

    print("Hi welcome to my chatbot! Type quit to exit!")
    print("I am a calculator and you can also chat with me!")

    while True:
        user_input = input("\nYou: ").strip()

        if user_input.lower() == "quit":
            break

        print("\nAssistant: ", end = "")

        for chunk in agent_executor.stream(
            {"messages": [HumanMessage(content=user_input)]}
        ):
            if "agent" in chunk and "messages" in chunk["agent"]:
                for message in chunk["agent"]["messages"]:
                    print(message.content, end = "")

        print()

if __name__ == "__main__":
    main()