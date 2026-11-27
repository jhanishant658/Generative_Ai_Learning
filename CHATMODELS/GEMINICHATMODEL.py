from langchain_google_genai import ChatGoogleGenerativeAI

from dotenv import load_dotenv
load_dotenv()


chatModel = ChatGoogleGenerativeAI(model="gemini-3.8-flash")
output = chatModel.invoke("What is the capital of India")

print(output.content)
