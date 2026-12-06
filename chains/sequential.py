from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser , JsonOutputParser
from langchain_core.prompts import PromptTemplate
load_dotenv()

chatModel = ChatGroq(model="openai/gpt-oss-20b")
prompt1 = PromptTemplate(
    input_variables=["product"],
    template='I want to buy a new {product}. Can you provide me with the details of a good one? Please respond  the following fields: name, model, price, description.  \n {format_instructions}',
    partial_variables={"format_instructions": JsonOutputParser().get_format_instructions()}
)
prompt2 = PromptTemplate(
    input_variables=["name", "model", "price", "description"],
    template=(
        "Provide the details of this product in a readable format:\nName:"
        " {name}\nModel: {model}\nPrice: {price}\nDescription: {description}"
    )
)
parser1 = JsonOutputParser()
parser2 = StrOutputParser()
chain = prompt1|chatModel|parser1|prompt2|chatModel|parser2
product = chain.invoke({"product": "laptop"})
print(product)
