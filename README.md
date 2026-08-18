# 🤖 RAG Chatbot — LangChain + OpenRouter + FAISS + TTS

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python)
![LangChain](https://img.shields.io/badge/LangChain-RAG-green?style=for-the-badge)
![OpenRouter](https://img.shields.io/badge/OpenRouter-LLM-orange?style=for-the-badge)
![FAISS](https://img.shields.io/badge/FAISS-VectorStore-red?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)

**A modular RAG (Retrieval-Augmented Generation) chatbot that reads your documents, understands them, and answers questions — with voice output!**

</div>

---

## ✨ Features

- 📄 **Document Intelligence** — Load `.txt` and `.pdf` files and ask questions about them
- 🔍 **Semantic Search** — Uses FAISS vector store + HuggingFace embeddings (`all-MiniLM-L6-v2`)
- 🧠 **LLM Integration** — Powered by OpenRouter API (default: `moonshotai/kimi-k2:free`)
- 🗣️ **Text-to-Speech** — Speaks answers aloud using `gTTS` + `mpg123`
- 💬 **Multi-Turn Memory** — Remembers full conversation history (Ollama variant)
- 🔌 **Multiple Variants** — Three chatbot flavors included (see below)

---

## 🗂️ Project Structure

```
Rag_chatbot/
│
├── 📁 chatbot/                    # Simple chatbot (no RAG, multi-turn memory)
│   └── chatbot.py                 # Direct OpenRouter API chat
│
├── 📁 chatbot _withrag/           # Standalone RAG chatbot (no LangChain)
│   ├── main.py                    # FAISS + OpenRouter + TTS
│   └── documents/                 # ← Put your PDFs/TXTs here
│       └── (your documents...)
│
├── 📁 chatbot_ollama/             # Local chatbot using Ollama
│   └── main.py                    # Uses qwen2.5vl:7b locally
│
├── 📁 docs/                       # Documents for the LangChain RAG variant
│   └── (your PDFs/TXTs here...)
│
├── config.py                      # API key config (loaded from env var)
├── docs_loader.py                 # PDF/TXT loader + text splitter (LangChain)
├── vectorstore_builder.py         # FAISS vectorstore builder (LangChain)
├── llm_chain.py                   # LangChain LLM chain (OpenRouter)
├── speak.py                       # Text-to-speech utility
├── main.py                        # 🚀 Main entry point (LangChain RAG)
├── requirements.txt               # Python dependencies
├── .env.example                   # Environment variable template
└── .gitignore
```

---

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/DAVID4977/Rag_chatbot.git
cd Rag_chatbot
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
source .venv/bin/activate        # Linux / macOS
# .venv\Scripts\activate         # Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Your API Key

Get your free API key from [OpenRouter](https://openrouter.ai/).

```bash
# Linux / macOS
export OPENROUTER_API_KEY="sk-or-v1-your-key-here"

# Or create a .env file:
cp .env.example .env
# Then edit .env and add your key
```

### 5. Add Your Documents

Place your `.pdf` or `.txt` files in the `docs/` folder:

```bash
cp your_document.pdf docs/
```

### 6. Run the Chatbot

```bash
python main.py
```

---

## 🧩 Chatbot Variants

### Variant 1 — 🔗 LangChain RAG (Main)
Full RAG pipeline using LangChain, FAISS, HuggingFace embeddings, and OpenRouter.

```bash
# Add docs to docs/ folder, then:
python main.py
```

### Variant 2 — 📦 Standalone RAG (No LangChain)
Pure Python RAG with FAISS + Sentence Transformers + OpenRouter.

```bash
# Add docs to chatbot _withrag/documents/ folder, then:
cd "chatbot _withrag"
python main.py
```

### Variant 3 — 💬 Simple Chatbot (Multi-turn, No RAG)
Direct OpenRouter API chatbot with conversation memory.

```bash
cd chatbot
python chatbot.py
```

### Variant 4 — 🦙 Ollama Local Chatbot
Fully offline chatbot using a local Ollama model. No API key needed!

> ⚠️ Requires [Ollama](https://ollama.com/) installed with `qwen2.5vl:7b` pulled.

```bash
ollama pull qwen2.5vl:7b
cd chatbot_ollama
python main.py
```

---

## ⚙️ How It Works (LangChain RAG Flow)

```
User Query
    │
    ▼
Load PDF/TXT docs ──► Split into chunks ──► Embed with MiniLM
                                                    │
                                                    ▼
                                            FAISS Vector Store
                                                    │
                                    ┌───────────────┘
                                    ▼
                          Top-K Similarity Search
                                    │
                                    ▼
                          Retrieved Context Chunks
                                    │
                                    ▼
                    LLM (OpenRouter / Kimi K2) generates answer
                                    │
                                    ▼
                         Text + 🔊 Voice Response
```

---

## 📦 Dependencies

| Package | Purpose |
|---|---|
| `langchain` | RAG pipeline orchestration |
| `openai` | OpenAI-compatible client for OpenRouter |
| `faiss-cpu` | Vector similarity search |
| `sentence-transformers` | HuggingFace embedding model |
| `pypdf` | PDF text extraction |
| `gtts` | Google Text-to-Speech |
| `ollama` | Local LLM via Ollama (variant 4) |
| `mpg123` | Audio playback (install via system package manager) |

### System Dependencies (Linux)

```bash
sudo apt install mpg123
```

---

## 🔐 Security Notes

- **Never hardcode API keys** in your source code.
- Set your key via environment variable: `export OPENROUTER_API_KEY="..."`
- The `.env` file is listed in `.gitignore` — it will never be committed.
- Use `.env.example` as a safe template for collaborators.

---

## 🧪 Tested Models (OpenRouter)

| Model | Free Tier | Notes |
|---|---|---|
| `moonshotai/kimi-k2:free` | ✅ Yes | Default — great for Q&A |
| `google/gemma-3-27b-it:free` | ✅ Yes | Strong reasoning |
| `meta-llama/llama-3.1-8b-instruct:free` | ✅ Yes | Fast & lightweight |

Change the model in `llm_chain.py` or `main.py`.

---

## 🛠️ Configuration

| Variable | Default | Description |
|---|---|---|
| `OPENROUTER_API_KEY` | *(required)* | Your OpenRouter API key |
| `chunk_size` | `300` | Text chunk size for splitting |
| `chunk_overlap` | `50` | Overlap between chunks |
| `k` (retrieval) | `3` | Number of context chunks retrieved |

---

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch: `git checkout -b feature/my-feature`
3. Commit your changes: `git commit -m 'Add my feature'`
4. Push to the branch: `git push origin feature/my-feature`
5. Open a Pull Request

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

**David R** — [GitHub @DAVID4977](https://github.com/DAVID4977)

> Built with ❤️ using LangChain, FAISS, and OpenRouter
