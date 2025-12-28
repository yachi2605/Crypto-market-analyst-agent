from langchain_core.messages import HumanMessage


from app import react_graph_memory as react_graph

def run_case(prompt: str, thread_id: str):
    print("\n" + "=" * 90)
    print("PROMPT:", prompt)
    print("=" * 90)

    messages = [HumanMessage(content=prompt)]

    out = react_graph.invoke(
        {"messages": messages},
        config={"configurable": {"thread_id": thread_id}}
    )

    print("\n--- FULL TRACE ---")
    for m in out["messages"]:
        try:
            m.pretty_print()
        except Exception:
            print(m)


if __name__ == "__main__":
    # 1) crypto_list_tool
    run_case(
        "Show me five random cryptocurrencies and their symbols.",
        thread_id="t6-list"
    )

    # 2) crypto_data_tool
    run_case(
        "Give me current data for BTC and explain the key metrics in bullets.",
        thread_id="t6-btc"
    )

    # 3) crypto_news_tool
    run_case(
        "Give me five recent articles on Ethereum, including titles and links.",
        thread_id="t6-news-eth"
    )

    # 4) Combined reasoning (multi-tool)
    run_case(
        "Compare BTC and ETH: current data + 3 latest headlines each. Which looks stronger short-term? Keep it concise.",
        thread_id="t6-compare"
    )