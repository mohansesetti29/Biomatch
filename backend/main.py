from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware

from schemas import DNASequenceInput, PredictionResponse
from model.predict import DNAPredictor
from storage.database import PredictionDatabase
from llm.groq_explain import GroqExplainer
from utils.helpers import timestamp

app = FastAPI(
    title="BioMatch API",
    description="AI-Powered DNA Sequence Classification System",
    version="1.0.0",
)

# CORS (React frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # OK for local dev
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Core components
predictor = DNAPredictor()
db = PredictionDatabase()
explainer = GroqExplainer()

# -----------------------------
# Health Check
# -----------------------------
@app.get("/")
def health_check():
    return {
        "status": "ok",
        "service": "BioMatch API",
    }

# -----------------------------
# Prediction Endpoint
# -----------------------------
@app.post("/predict", response_model=PredictionResponse)
def predict(req: DNASequenceInput):
    try:
        label, confidence = predictor.predict(req.sequence)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    explanation = explainer.explain(label, confidence)
    ts = timestamp()

    db.save(
        sequence=req.sequence,
        label=label,
        confidence=confidence,
        timestamp=ts,
    )

    return PredictionResponse(
        sequence_length=len(req.sequence),
        label=label,
        confidence=confidence,
        explanation=explanation,
        timestamp=ts,
    )

# -----------------------------
# History Endpoint
# -----------------------------
@app.get("/history")
def get_history(limit: int = Query(10, ge=1, le=100)):
    return db.get_recent(limit)

# -----------------------------
# Stats Endpoint
# -----------------------------
@app.get("/stats")
def get_stats():
    return db.get_stats()
