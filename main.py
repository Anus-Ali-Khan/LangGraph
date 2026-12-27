from dotenv import load_dotenv
from typing import Annotated, Literal
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langchain.chat_models import init_chat_model
from pydantic import BaseModel, Field 
from typing_extensions import TypedDict

load_dotenv()



llm = init_chat_model(
    "gemini-2.5-flash",
    model_provider="google_genai"
)


class State(TypedDict):
    messages: Annotated[list,add_messages]


graph_builder = StateGraph(State)

def chatbot(state:State):
    return {"messages": [llm.invoke(state["messages"])]}