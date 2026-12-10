
from langchain.agents import create_agent
from customer_support import (
    get_product_info,
    list_all_products,
    compare_product_prices,
    get_product_description
)
from langchain_groq import ChatGroq
from langgraph.checkpoint.memory import InMemorySaver

chatModel = ChatGroq(model="openai/gpt-oss-20b")

checkpointer = InMemorySaver()

agent = create_agent(
    model=chatModel,
    tools=[
        get_product_info,
        list_all_products,
        compare_product_prices,
        get_product_description
    ],
    system_prompt=(
        "You are a customer support agent. "
        "Use the tools provided to assist customers "
        "with their product inquiries."
    ),
    checkpointer=checkpointer
)

config = {
    "configurable": {
        "thread_id": "customer_123"
    }
}

while True:
    user_input = input("User: ")

    if user_input.lower() == "exit":
        break

    response = agent.invoke(
        {
            "messages": [
                {"role": "user", "content": user_input}
            ]
        },
        config=config
    )

    print("AI:", response["messages"][-1].content)
