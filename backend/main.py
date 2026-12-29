from datetime import datetime, timezone
from pathlib import Path
from typing import List, Optional
import math
import joblib
from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

BASE_DIR = Path(__file__).resolve().parent.parent
MODELS_DIR = BASE_DIR / "models"

vectorizer = joblib.load(MODELS_DIR / "tfidf_vectorizer.joblib")
model = joblib.load(MODELS_DIR / "linearsvc_sqli_model.joblib")

app = FastAPI(title="SQLi Tespit API", version="0.2.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

SUSPICIOUS_TOKENS = [
    "'", '"', "--", "/*", "*/", "union", "select", "drop",
    "insert", "update", "delete", "or 1=1", "sleep(", "benchmark(", "xp_"
]

MODEL_METRICS = {
    "best_model": "LinearSVC (balanced)",
    "selection_reason": (
        "En yüksek genel doğruluk (0.9975) ve F1-skoru (0.9963) ile saldırı yakalama "
        "(Recall: 0.9939) ve düşük yanlış alarm (Precision: 0.9987) dengesini sunduğu için seçildi."
    ),
    "models": [
        {
            "name": "Logistic Regression (balanced)",
            "accuracy": 0.9957,
            "precision": 0.9996,
            "recall": 0.9877,
            "f1_score": 0.9936,
        },
        {
            "name": "LinearSVC (balanced)",
            "accuracy": 0.9975,
            "precision": 0.9987,
            "recall": 0.9939,
            "f1_score": 0.9963,
        },
        {
            "name": "MultinomialNB (alpha=0.1)",
            "accuracy": 0.9778,
            "precision": 0.9420,
            "recall": 0.9956,
            "f1_score": 0.9681,
        },
    ],
}

HISTORY_LOG: List[dict] = []
NEXT_ID = 1


class QueryRequest(BaseModel):
    query: str = Field(..., min_length=1, max_length=4000)


def find_suspicious_parts(query: str) -> List[str]:
    lowered = query.lower()
    return [tok for tok in SUSPICIOUS_TOKENS if tok in lowered]


def score_query(query: str) -> dict:
    vec = vectorizer.transform([query])
    pred = int(model.predict(vec)[0])
    margin = float(model.decision_function(vec)[0])
    confidence = 1.0 / (1.0 + math.exp(-abs(margin)))
    suspicious = find_suspicious_parts(query)

    if pred == 1 and confidence >= 0.85:
        risk_level = "Yüksek"
    elif pred == 1 or len(suspicious) >= 2:
        risk_level = "Orta"
    else:
        risk_level = "Düşük"

    return {
        "is_sqli": bool(pred == 1),
        "label": "SQLi" if pred == 1 else "Normal",
        "confidence": round(confidence, 4),
        "risk_level": risk_level,
        "suspicious_parts": suspicious,
    }


@app.post("/analyze")
def analyze_query(payload: QueryRequest):
    global NEXT_ID
    result = score_query(payload.query)
    record = {
        "id": NEXT_ID,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "query": payload.query,
        **result,
    }
    NEXT_ID += 1
    HISTORY_LOG.append(record)
    return record


@app.post("/quick-check")
def quick_check(payload: QueryRequest):
    result = score_query(payload.query)
    return {
        "is_sqli": result["is_sqli"],
        "risk_level": result["risk_level"],
        "confidence": result["confidence"],
    }


@app.get("/history")
def get_history(
    search: Optional[str] = Query(default=None),
    label: Optional[str] = Query(default=None),
):
    items = HISTORY_LOG
    if label and label.lower() != "all":
        items = [x for x in items if x["label"].lower() == label.lower()]
    if search:
        q = search.lower()
        items = [x for x in items if q in x["query"].lower()]
    return {"count": len(items), "items": list(reversed(items))}


@app.delete("/history")
def clear_history():
    deleted_count = len(HISTORY_LOG)
    HISTORY_LOG.clear()
    return {"cleared": True, "deleted_count": deleted_count}


@app.get("/models/metrics")
def get_model_metrics():
    return MODEL_METRICS
