from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
import requests

app = FastAPI()

# CORS setup for local frontend testing
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

OLLAMA_ENDPOINT = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "mistral:latest"

@app.post("/talk-to-npc/")
async def talk_to_npc(request: Request):
    data = await request.json()
    user_input = data.get("message", "")
    npc_personality = data.get("personality", " ")

    prompt = f"""{npc_personality}
Respond in the shortest way possible

User: {user_input}
NPC:"""


    try:
        response = requests.post(OLLAMA_ENDPOINT, json={
            "model": OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False
        })

        if response.status_code == 200:
            result = response.json()
            npc_reply = result.get("response", "").strip()
            return {"message": npc_reply}  # ✅ Frontend expects this key!
        else:
            return {"message": "Hmm... the winds are silent right now."}

    except Exception as e:
        return {"message": f"Error: {str(e)}"}
