from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

load_dotenv()
chatModel = ChatGroq(model="openai/gpt-oss-20b")
chatHistory = []
SystemMessage(content="You are a helpful assistant.")
chatHistory.append(SystemMessage(content="You are a helpful assistant."))
while True:
    user_input = input("User: ")
    if user_input.lower() == "exit":
        break
    chatHistory.append(HumanMessage(content=user_input))
    output = chatModel.invoke(chatHistory)
    print("AI:", output.content)
    chatHistory.append(AIMessage(content=output.content))
