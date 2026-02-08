from dotenv import load_dotenv
from langchain_classic.document_loaders.parsers import language
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import  HumanMessage,SystemMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.8,
    max_tokens=1024,
    timeout=None,
    max_retries=2,
)
# messages = [
#     SystemMessage(content="You are a helpful assistant that translates English to French. Translate the user sentence."),
#     HumanMessage(content="I love programming.")
# ]
system_prompt = "You are a helpful assistant that translates into {language}. Translate the user sentence."
prompt_template = ChatPromptTemplate.from_messages(
    [
        ("system", system_prompt),
        ("user", "{text}"),
    ]
)
parser = StrOutputParser()

chain  =prompt_template |  model | parser


if __name__ == "__main__":
    print(chain.invoke({
        "language":"Spanish",
        "text":"Salam"
    }))
