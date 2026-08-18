from docs_loader import load_documents, split_documents
from vectorstore_builder import build_vectorstore, retrieve_context
from llm_chain import ask_llm
from speak import speak

# Load and process docs
docs = load_documents("docs")
chunks = split_documents(docs)

# Vector store setup
vectorstore = build_vectorstore(chunks)

# Chat loop
print("LangChain RAG Chatbot is ready. Type 'exit' to quit.")
while True:
    query = input("\nYou: ")
    if query.lower() in ["exit", "quit"]:
        break

    context_docs = retrieve_context(query, vectorstore)
    context = "\n---\n".join([doc.page_content for doc in context_docs])
    answer = ask_llm(context, query)

    print("\nAI:", answer, "\n")
    speak(answer)
