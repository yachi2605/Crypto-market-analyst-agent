import uuid
import streamlit as st
from langchain_core.messages import HumanMessage

from main import react_graph_memory


st.set_page_config(page_title="Crypto Market Analyst Agent", page_icon="🧠", layout="centered")

st.title("🧠 Crypto Market Analyst Agent")
st.caption("Tool-using LangGraph agent with memory. Ask about coins, metrics, and news. (Type: BTC, ETH, SOL, etc.)")

# ---- Session state init ----
if "thread_id" not in st.session_state:
    st.session_state.thread_id = f"streamlit-{uuid.uuid4().hex[:10]}"

if "messages" not in st.session_state:
    # messages shown in UI (role/content)
    st.session_state.messages = [
        {"role": "assistant", "content": "Hi! Ask me about crypto prices/metrics or news. I’ll use tools for real data."}
    ]


config = {"configurable": {"thread_id": st.session_state.thread_id}}

# ---- Render chat history ----
for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

# ---- Input box ----
user_input = st.chat_input("Ask a crypto question…")

if user_input:
    # Show user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Run agent
    with st.chat_message("assistant"):
        with st.spinner("Analyzing…"):
            try:
                result = react_graph_memory.invoke(
                    {"messages": [HumanMessage(content=user_input)]},
                    config=config
                )
                # Pull last AI message from the returned trace
                last_ai = next(
                    (m for m in reversed(result["messages"]) if getattr(m, "type", None) == "ai"),
                    None
                )
                reply = last_ai.content if last_ai else "🤖 Agent: [No reply]"
            except Exception as e:
                reply = f"Sorry — something went wrong:\n\n`{e}`"

        st.markdown(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})

# ---- Sidebar tools ----
with st.sidebar:
    st.header("Session")
    st.write("Thread ID (memory key):")
    st.code(st.session_state.thread_id)

    if st.button("🧹 Clear chat (new memory thread)"):
        st.session_state.thread_id = f"streamlit-{uuid.uuid4().hex[:10]}"
        st.session_state.messages = [
            {"role": "assistant", "content": "New session started. What coin should we analyze?"}
        ]
        st.rerun()

    st.divider()
    st.subheader("Test prompts")
    st.write("- Compare BTC and ETH with real data + 3 headlines each")
    st.write("- Give me current data for BTC and explain key metrics")
    st.write("- Give me five recent Ethereum articles with links")