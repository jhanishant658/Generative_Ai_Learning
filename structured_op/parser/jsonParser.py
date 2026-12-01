from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import PromptTemplate
load_dotenv()

chatModel = ChatGroq(model="openai/gpt-oss-20b")
parser = JsonOutputParser()
template = PromptTemplate(
    input_variables=["product"],
    template='I want to buy a new laptop. Can you provide me with the details of a good one? Please respond in JSON format with the following fields: name, model, price, description. The product is: {product} \n {format_instructions}',
    partial_variables={"format_instructions": parser.get_format_instructions()}
    
)
# limitation of this parser is that you will not decide how will be the output of parser
chain = template | chatModel | parser
print(chain.invoke({"product": "laptop"})) 
