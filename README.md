\# 🧠 Mythos AI - NPC Chat App



Talk to mythological AI-powered NPCs. A React + FastAPI project that uses local LLMs via Ollama.



\## 🌐 Tech Stack

\- Frontend: React

\- Backend: FastAPI

\- LLM: Mistral via Ollama

\- Embeddings: Nomic

\- Local AI, no OpenAI key needed



\## 🚀 Getting Started



\### Backend

```bash

cd backend

python -m venv venv

source venv/bin/activate  # or venv\\Scripts\\activate on Windows

pip install -r requirements.txt

ollama run mistral

uvicorn main:app --reload



