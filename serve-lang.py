from dotenv import load_dotenv
from langchain_classic.document_loaders.parsers import language
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import  HumanMessage,SystemMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from fastapi import FastAPI
from langserve  import add_routes
load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.8,
    max_tokens=1024,
    timeout=None,
    max_retries=2,
)

system_prompt = "You are a helpful assistant that translates into {language}. Translate the user sentence."
prompt_template = ChatPromptTemplate.from_messages(
    [
        ("system", system_prompt),
        ("user", "{text}"),
    ]
)
parser = StrOutputParser()

chain  =prompt_template |  model | parser

app = FastAPI(
    title="Translate Chat API",
    description="Translate Chat API",
    version="1.0",
    openapi_url="/openapi.json",
    docs_url="/docs",
    redoc_url="/redoc",
)

add_routes(app,chain,path="/chain")

@app.get("/")
async def root():
    return {"message": "Hello World"}


if __name__ == "__main__":
   import uvicorn as uvicorn
   uvicorn.run(app, host="0.0.0.0", port=8000)
