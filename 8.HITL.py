from dotenv import load_dotenv
import os
load_dotenv()
from langgraph.graph import StateGraph, START, END
from typing import TypedDict,Annotated
from langgraph.graph.message import add_messages
from langchain.chat_models import init_chat_model
from langgraph.prebuilt import ToolNode,tools_condition
from langchain_core.tools import tool
from langgraph.types import interrupt,Command
from langgraph.checkpoint.memory import MemorySaver
memory=MemorySaver()
class State(TypedDict):
    messages:Annotated[list,add_messages]



@tool
def get_stock_price(symbol:str)->float:
    """Get the stock price of a company given its symbol."""
    # For demonstration purposes, we'll return a dummy stock price.
    # return f"The current stock price of {symbol} is $123.45."
    return {
        "MSFT":200.3,
        "AAPL":300.5,
        "GOOGL":150.2
    }.get(symbol, 0.0)
@tool
def buy_stocks(symbol:str,quantity:int,total_cost:float)->str:
    """Buy a certain quantity of stock for a given symbol."""
    # For demonstration purposes, we'll return a dummy confirmation message.
    decision=interrupt(f"Approve buying these stocks with total cost ${total_cost}?")
    if not decision:
        return Command("Buying stocks cancelled by user.")
    else:
        return f"Bought {quantity} shares of {symbol} for ${total_cost}."

tools=[get_stock_price,buy_stocks]   

llm = init_chat_model("openai:gpt-5")

llm_with_tools=llm.bind_tools(tools)

def chatbot(state:State) -> State:
    
    return {"messages": [llm_with_tools.invoke(state['messages'])]}
#return {"messages":[llm.invoke(state['messages']).content]}
builder = StateGraph(State)
builder.add_node(chatbot)
builder.add_node("tools",ToolNode(tools))

builder.add_edge(START, "chatbot")
builder.add_conditional_edges("chatbot", tools_condition)

builder.add_edge("tools", "chatbot")
builder.add_edge("chatbot",END)
graph=builder.compile(checkpointer=memory)

# from IPython.display import display,Image
# display(Image(graph.get_graph().draw_mermaid_png()))
config={'configurable':{'thread_id':"buy_thread"}}
msg="what is the current price of 10 MSFT stocks?"
state=graph.invoke({"messages":[{"role":"user","content":msg}]},config=config)
# print(state)
print(state["messages"][-1].content)
msg="buy 10 MSFT stocks at current price."
state=graph.invoke({"messages":[{"role":"user","content":msg}]},config=config)
# print(state)
# print(state["messages"][-1].content)
print(state.get("__interrupt__"))
decision =input("Approve yes or no to proceed with buying stocks: ")
state=graph.invoke(Command(resume=decision),config=config)

print(state["messages"][-1].content)