import os
import json
import requests
from typing import Any, Dict, List, Optional

from dotenv import load_dotenv
from newsapi import NewsApiClient

from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langchain_core.messages import SystemMessage

from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import MessagesState
from langgraph.prebuilt import tools_condition, ToolNode
from langgraph.checkpoint.memory import MemorySaver


# -----------------------------
# Load env + validate keys
# -----------------------------
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
FREECRYPTO_TOKEN = os.getenv("FREECRYPTO_TOKEN")
NEWSAPI_KEY = os.getenv("NEWSAPI_KEY")

missing = [k for k, v in {
    "OPENAI_API_KEY": OPENAI_API_KEY,
    "FREECRYPTO_TOKEN": FREECRYPTO_TOKEN,
    "NEWSAPI_KEY": NEWSAPI_KEY
}.items() if not v]

if missing:
    raise SystemExit(f"Missing required env vars in .env: {', '.join(missing)}")

llm = ChatOpenAI(model="gpt-4.1")


# -----------------------------
# Tools
# -----------------------------
MAX_TOOL_CHARS = 12000

def _cap(s: str, limit: int = MAX_TOOL_CHARS) -> str:
    if len(s) <= limit:
        return s
    return s[:limit] + "\n...TRUNCATED (tool output too large)"
@tool
def crypto_list_tool(limit: int = 25) -> str:
    """
    Fetches a list of available cryptocurrencies (symbol + name) from FreeCryptoAPI.
    Args:
        limit (int): Max number of coins to return (to keep responses compact).
    Returns:
        str: JSON string: {"status": true, "coins": [{"symbol": "...", "name": "..."}, ...]}
    """
    url = "https://api.freecryptoapi.com/v1/getCryptoList"
    headers = {"Authorization": f"Bearer {FREECRYPTO_TOKEN}"}

    try:
        resp = requests.get(url, headers=headers, timeout=30)
    except Exception as e:
        return json.dumps({"status": False, "error": f"Request failed: {str(e)}"})

    try:
        data = resp.json()
    except Exception:
        return json.dumps({"status": False, "error": "Invalid JSON from API"})

    # ---- Normalize: find the coin list no matter how the API wraps it ----
    coin_list = None

    if isinstance(data, list):
        coin_list = data
    elif isinstance(data, dict):
        # common wrapper keys APIs use
        for key in ["data", "coins", "result", "results", "cryptos", "list"]:
            if key in data and isinstance(data[key], list):
                coin_list = data[key]
                break

    # If we found a list, slim it
    if isinstance(coin_list, list):
        slim = []
        for item in coin_list[: max(1, int(limit))]:
            if not isinstance(item, dict):
                continue
            sym = item.get("symbol") or item.get("Symbol") or item.get("ticker")
            nm = item.get("name") or item.get("Name")
            if sym or nm:
                slim.append({"symbol": sym, "name": nm})


        return _cap(json.dumps({"status": True, "coins": slim, "returned": len(slim)}, indent=2))
    # Last resort: return only metadata (NOT the full payload)
  
    return _cap(json.dumps({
        "status": False,
        "error": "Unexpected response shape from getCryptoList; could not locate coin list safely.",
        "type": str(type(data)),
        "keys": list(data.keys()) if isinstance(data, dict) else None
    }, indent=2))

@tool
def crypto_data_tool(symbol: str) -> str:
    """Fetches detailed market data for a single crypto symbol from FreeCryptoAPI."""
    url = "https://api.freecryptoapi.com/v1/getData"
    headers = {"Authorization": f"Bearer {FREECRYPTO_TOKEN}"}
    params = {"symbol": symbol.upper().strip()}

    try:
        resp = requests.get(url, headers=headers, params=params, timeout=30)
    except Exception as e:
        return json.dumps({"status": False, "error": f"Request failed: {str(e)}"})

    try:
        data = resp.json()
    except Exception:
        return json.dumps({"status": False, "error": "Invalid JSON from API"})

    return _cap(json.dumps(data, indent=2))
   


@tool
def crypto_news_tool(query: str, max_items: int = 5) -> str:
    """Fetches recent crypto news from NewsAPI and returns a condensed list."""
    newsapi = NewsApiClient(api_key=NEWSAPI_KEY)

    try:
        res = newsapi.get_everything(
            q=query,
            language="en",
            sort_by="publishedAt",
            page=1,
        )
    except Exception as e:
        return json.dumps({"status": False, "error": f"NewsAPI request failed: {str(e)}"})

    articles = res.get("articles", []) or []
    slim: List[Dict[str, Any]] = []
    for a in articles[: max(1, int(max_items))]:
        slim.append({
            "title": a.get("title"),
            "source": (a.get("source") or {}).get("name"),
            "url": a.get("url"),
            "publishedAt": a.get("publishedAt"),
        })

    out = {
        "status": res.get("status", "unknown"),
        "totalResults": res.get("totalResults", 0),
        "returned": len(slim),
        "articles": slim,
    }
    return _cap(json.dumps(out, indent=2))


# -----------------------------
# System prompt + tool binding
# -----------------------------
SYSTEM_PROMPT = """
You are a Crypto Market Analyst.

Rules:
- Use tools for factual data; never fabricate prices/metrics.
- If you can't fetch data, say so and suggest next steps.

Output format:
1) Summary
2) Data (include field names)
3) What it means
4) Next steps
"""
system_message = SystemMessage(content=SYSTEM_PROMPT)

tools = [crypto_list_tool, crypto_data_tool, crypto_news_tool]
llm_with_tools = llm.bind_tools(tools)

def assistant(state: MessagesState):
    response = llm_with_tools.invoke([system_message] + state["messages"])
    return {"messages": [response]}

tool_node = ToolNode(tools=tools)


# -----------------------------
# Build graph
# -----------------------------
builder = StateGraph(MessagesState)
builder.add_node("assistant", assistant)
builder.add_node("tools", tool_node)

builder.add_edge(START, "assistant")
builder.add_conditional_edges("assistant", tools_condition, {"tools": "tools", END: END})
builder.add_edge("tools", "assistant")

react_graph_stateless = builder.compile()
memory = MemorySaver()
react_graph_memory = builder.compile(checkpointer=memory)
from langchain_core.messages import HumanMessage

if __name__ == "__main__":
    config = {"configurable": {"thread_id": "crypto-thread-1"}}

    # Turn 1: establish context
    out1 = react_graph_memory.invoke(
        {"messages": [HumanMessage(content="Let's focus on ETH today. Give me current ETH data and 2 key takeaways.")]},
        config=config
    )
    print("\n--- MEMORY TURN 1 ---")
    print(out1["messages"][-1].content)

    # Turn 2: follow-up WITHOUT repeating ETH
    out2 = react_graph_memory.invoke(
        {"messages": [HumanMessage(content="Now give me 3 recent headlines and what they imply short-term.")]},
        config=config
    )
    print("\n--- MEMORY TURN 2 (should still be ETH) ---")
    print(out2["messages"][-1].content)