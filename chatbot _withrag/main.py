import faiss
import requests
import json
import os
from sentence_transformers import SentenceTransformer
from typing import List
from pypdf import PdfReader
from gtts import gTTS
import uuid

def speak(text):
    tts = gTTS(text=text, lang='en')
    filename = f"/tmp/{uuid.uuid4().hex}.mp3"
    tts.save(filename)
    os.system(f"mpg123 {filename}")
    os.remove(filename)


embedder = SentenceTransformer("all-MiniLM-L6-v2")

def load_documents(folder_path: str) -> List[str]:
    all_documents = []
    for file in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file)

        if file.endswith(".txt"):
            with open(file_path, "r", encoding="utf-8") as f:
                all_documents.append(f.read())

        elif file.endswith(".pdf"):
            try:
                reader = PdfReader(file_path)
                pdf_text = ""
                for page in reader.pages:
                    pdf_text += page.extract_text() + "\n"
                all_documents.append(pdf_text)
            except Exception as e:
                print(f"Error reading {file}: {e}")

    return all_documents

def split_text(text, chunk_size=300):
    return [text[i:i+chunk_size] for i in range(0, len(text), chunk_size)]

# Build FAISS index from documents
def build_faiss_index(documents: List[str]):
    if not documents:
        raise ValueError("No documents found in the 'documents/' folder.")

    chunks = []
    for doc in documents:
        chunks.extend(split_text(doc))

    embeddings = embedder.encode(chunks)
    index = faiss.IndexFlatL2(embeddings[0].shape[0])
    index.add(embeddings)
    return index, chunks, embeddings

# Search using the vector store
def search(query: str, index, chunks, k=3):
    query_embedding = embedder.encode([query])
    D, I = index.search(query_embedding, k)
    return [chunks[i] for i in I[0]]

# Call OpenRouter API with retrieved context
def ask_openrouter(query: str, context: str, api_key: str):
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "moonshotai/kimi-k2:free",
        "messages": [
            {
                "role": "system",
                "content": "You are a general purpose assistant. In case the user needs an answer according to the given PDF, answer from the context provided."
            },
            {
                "role": "user",
                "content": f"Context:\n{context}\n\nQuestion:\n{query}"
            }
        ]
    }

    response = requests.post("https://openrouter.ai/api/v1/chat/completions",
                             headers=headers, data=json.dumps(payload))

    if response.status_code == 200:
        return response.json()["choices"][0]["message"]["content"]
    else:
        return f"Error {response.status_code}: {response.text}"


# Load API key from environment variable
API_KEY = os.environ.get("OPENROUTER_API_KEY", "")
if not API_KEY:
    raise ValueError("OPENROUTER_API_KEY environment variable is not set. "
                     "Please run: export OPENROUTER_API_KEY='sk-or-v1-your-key-here'")

documents = load_documents("documents")
index, chunks, embeddings = build_faiss_index(documents)

print("RAG Chatbot is ready. Type your question or 'exit' to quit.")

while True:
    query = input("You: ")
    if query.lower() in ["exit", "quit"]:
        break

    # Vector search for relevant context
    context = "\n---\n".join(search(query, index, chunks))

    # Get LLM response from OpenRouter
    answer = ask_openrouter(query, context, API_KEY)

    # Print and speak the answer
    print("\nAI:", answer, "\n")
    speak(answer)
