import os
from pypdf import PdfReader
from langchain.document_loaders import TextLoader, PyPDFLoader
from langchain.text_splitter import CharacterTextSplitter

def load_documents(folder_path):
    documents = []
    for file in os.listdir(folder_path):
        path = os.path.join(folder_path, file)
        if file.endswith(".txt"):
            documents.append(TextLoader(path).load()[0])
        elif file.endswith(".pdf"):
            try:
                documents.extend(PyPDFLoader(path).load())
            except Exception as e:
                print(f"Error reading {file}: {e}")
    return documents

def split_documents(documents):
    splitter = CharacterTextSplitter(chunk_size=300, chunk_overlap=50)
    return splitter.split_documents(documents)
