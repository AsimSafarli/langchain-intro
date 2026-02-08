from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import  HumanMessage,SystemMessage
from langchain_core.output_parsers import StrOutputParser
load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.8,
    max_tokens=1024,
    timeout=None,
    max_retries=2,
)
messages = [
    SystemMessage(content="You are a helpful assistant that translates English to French. Translate the user sentence."),
    HumanMessage(content="I love programming.")
]
parser = StrOutputParser()
response = model.invoke(messages)

chain  = model | parser


if __name__ == "__main__":
    print(chain.invoke(messages))
