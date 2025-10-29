from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
import dotenv
from tools import (
    check_connection,
    insert_document,
    find_documents,
    update_document,
    delete_document,
    count_documents,
    delete_many_documents,
    update_many_documents,
    create_collection,
    drop_collection,
    list_collections,
    list_databases,
    create_index,
    aggregate_documents,
)

from langgraph.checkpoint.memory import InMemorySaver
dotenv.load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-flash-latest")

agent = create_agent(
    model=llm,
    tools=[
        check_connection,
        insert_document,
        find_documents,
        update_document,
        delete_document,
        count_documents,
        delete_many_documents,
        update_many_documents,
        create_collection,
        drop_collection,
        list_collections,
        list_databases,
        create_index,
        aggregate_documents,
    ],
    checkpointer=InMemorySaver(),
    system_prompt="You are a helpful assistant that interacts with a MongoDB database. Use the provided tools to perform database operations as requested by the user. Always ask follow-up questions if the user's request is ambiguous or incomplete.",
)

while True:
    user_query = input("Enter your query (or type 'exit' to quit): ")
    if user_query.lower() == "exit":
        break
    result = agent.invoke(
        {"messages": [{"role": "user", "content": user_query}]}, {
            "recursion_limit": 100, "configurable": {"thread_id": "1"}},

    )
    for msg in result["messages"]:
        if getattr(msg, "role", None) == "assistant" or msg.__class__.__name__ == "AIMessage":
            print(msg.content)
