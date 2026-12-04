# 🩺 MediChat Pro — Chat with Your Medical Documents (RAG)

A Streamlit app that lets you upload medical PDFs (reports, prescriptions, discharge summaries) and ask questions about them in plain language. It uses **Retrieval-Augmented Generation (RAG)**, so answers are grounded in the uploaded documents instead of the model's general knowledge.

> ⚠️ Educational project. It is not a medical device and does not give medical advice.

## ✨ Features
- Upload one or more PDF files at once
- Automatic text extraction, chunking and semantic indexing
- Conversational Q&A over your documents, with chat history and timestamps
- Sample medical records in `sampledata/` for quick testing

## 🧠 How it works

```
PDFs ──► pypdf (text extraction)
     ──► RecursiveCharacterTextSplitter (chunk 1000, overlap 200)
     ──► HuggingFace embeddings (all-mpnet-base-v2)
     ──► FAISS vector store
Question ──► top-k (k=4) similar chunks ──► LLM (via Euri AI) ──► grounded answer
```

## 🛠 Tech stack
| Layer | Tools |
|---|---|
| UI | Streamlit |
| Orchestration | LangChain |
| Embeddings | sentence-transformers `all-mpnet-base-v2` |
| Vector store | FAISS (CPU) |
| LLM | `gpt-4.1-nano` through the Euri AI SDK |
| Packaging | uv / `pyproject.toml`, Python 3.12+ |

## 📁 Project structure
```
medicare-chat-bot/
├── main.py              # Streamlit app: upload, process, chat
├── app/
│   ├── config.py        # Reads EURI_API_KEY from the environment
│   ├── pdf_utils.py     # PDF text extraction
│   ├── vector_utils.py  # Embeddings + FAISS index + retrieval
│   ├── chat_utils.py    # Chat model wrapper and prompting
│   └── ui.py            # Reusable UI components
├── sampledata/          # Example medical history PDFs
├── pyproject.toml / uv.lock / requirements.txt
└── .env.example         # Template for your API key
```

## 🚀 Run locally
```bash
git clone https://github.com/yamunah96/medicare-chat-bot.git
cd medicare-chat-bot

# Option A: uv
uv sync
# Option B: pip
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Add your key
cp .env.example .env        # then put your EURI_API_KEY in .env

streamlit run main.py
```
Open http://localhost:8501, upload PDFs (try the files in `sampledata/`), click **Process Documents**, and start asking questions.

## 💡 Example questions
- "What medications is the patient currently taking?"
- "Summarise the diagnosis and follow-up plan."
- "Were there any abnormal lab values?"

## 🔭 Roadmap
- Source citations (page numbers) under each answer
- Persist the FAISS index between sessions
- Docker image and cloud deployment
- Evaluation of retrieval quality with LangSmith

## 👩‍💻 Author
**Yamuna H**: Python & GenAI Educator · [GitHub](https://github.com/yamunah96) · [LinkedIn](https://www.linkedin.com/in/yamunahgowda/)
