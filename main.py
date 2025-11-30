from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# CORS ruxsat berish
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Netlify ham ishlashi uchun
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Essay(BaseModel):
    text: str

@app.post("/score")
def score(e: Essay):
    text = e.text.strip()

    chars = len(text)
    sentences = max(text.count("."), 1)
    score24 = min(24, max(5, chars // 40 + sentences))
    score75 = round(score24 * 75 / 24)

    return {
        "score24": score24,
        "score75": score75,
        "chars": chars,
        "sentences": sentences
    }
