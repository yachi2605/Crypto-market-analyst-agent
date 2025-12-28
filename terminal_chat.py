import uuid
from langchain_core.messages import HumanMessage

from main import react_graph_memory  # make sure this name matches your app.py


def main():
    print("\n🧠 Crypto Market Analysis Agent")
    print("Type your message and press Enter.")
    print("Exit with: exit / quit / Ctrl+C / Ctrl+D\n")

    # Persistent thread_id for the whole session
    thread_id = f"session-{uuid.uuid4().hex[:8]}"
    config = {"configurable": {"thread_id": thread_id}}

    while True:
        try:
            user_input = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n👋 Bye!")
            break

        if not user_input:
            continue
        if user_input.lower() in {"exit", "quit"}:
            print("👋 Bye!")
            break

        messages = [HumanMessage(content=user_input)]

        try:
            result = react_graph_memory.invoke({"messages": messages}, config)
        except Exception as e:
            print(f"🤖 Agent: Sorry — something went wrong: {e}\n")
            continue

        last_ai = next((m for m in reversed(result["messages"]) if getattr(m, "type", None) == "ai"), None)
        if last_ai:
            print(f"\nAgent: {last_ai.content}\n")
        else:
            print("\n🤖 Agent: [No reply]\n")


if __name__ == "__main__":
    main()