from langchain.chat_models import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage
from config import OPENROUTER_API_KEY
import os

os.environ["OPENAI_API_KEY"] = OPENROUTER_API_KEY
os.environ["OPENAI_BASE_URL"] = "https://openrouter.ai/api/v1"

def ask_llm(context, query):
    llm = ChatOpenAI(model="moonshotai/kimi-k2:free")
    messages = [
        SystemMessage(content="You are a helpful assistant. Compare the documents and user questions if the questions related to pdf then answer according to pdf if not then answer from externally."),
        HumanMessage(content=f"Context:\n{context}\n\nQuestion:\n{query}")
    ]
    return llm(messages).content
