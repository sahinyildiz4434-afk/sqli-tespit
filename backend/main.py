
from datetime import datetime, timezone
from pathlib import Path
from typing import List, Optional
import math
import json
import sqlite3
import joblib

from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field


BASE_DIR = Path(__file__).resolve().parent.parent
MODELS_DIR = BASE_DIR / "models"
HISTORY_DB = Path(__file__).resolve().parent / "history.db"

vectorizer = joblib.load(MODELS_DIR / "tfidf_vectorizer.joblib")
model = joblib.load(MODELS_DIR / "linearsvc_sqli_model.joblib")

app = FastAPI(title="SQLi Tespit API", version="0.3.0")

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


def get_db_connection():
    conn = sqlite3.connect(HISTORY_DB)
    conn.row_factory = sqlite3.Row
    return conn


def init_database():
    with get_db_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS analysis_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                query TEXT NOT NULL,
                is_sqli INTEGER NOT NULL,
                label TEXT NOT NULL,
                confidence REAL NOT NULL,
                risk_level TEXT NOT NULL,
                suspicious_parts TEXT NOT NULL
            )
        """)


init_database()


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


def save_history(query: str, result: dict):
    timestamp = datetime.now(timezone.utc).isoformat()

    with get_db_connection() as conn:
        cursor = conn.execute("""
            INSERT INTO analysis_history (
                timestamp,
                query,
                is_sqli,
                label,
                confidence,
                risk_level,
                suspicious_parts
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            timestamp,
            query,
            int(result["is_sqli"]),
            result["label"],
            result["confidence"],
            result["risk_level"],
            json.dumps(result["suspicious_parts"], ensure_ascii=False),
        ))

        record_id = cursor.lastrowid

    return {
        "id": record_id,
        "timestamp": timestamp,
        "query": query,
        **result,
    }


def row_to_dict(row):
    return {
        "id": row["id"],
        "timestamp": row["timestamp"],
        "query": row["query"],
        "is_sqli": bool(row["is_sqli"]),
        "label": row["label"],
        "confidence": row["confidence"],
        "risk_level": row["risk_level"],
        "suspicious_parts": json.loads(row["suspicious_parts"]),
    }


@app.post("/analyze")
def analyze_query(payload: QueryRequest):
    result = score_query(payload.query)
    record = save_history(payload.query, result)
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
    sql = "SELECT * FROM analysis_history WHERE 1=1"
    params = []

    if label and label.lower() != "all":
        sql += " AND LOWER(label) = LOWER(?)"
        params.append(label)

    if search:
        sql += " AND LOWER(query) LIKE LOWER(?)"
        params.append("%" + search + "%")

    sql += " ORDER BY id DESC"

    with get_db_connection() as conn:
        rows = conn.execute(sql, params).fetchall()

    items = [row_to_dict(row) for row in rows]

    return {
        "count": len(items),
        "items": items,
    }


@app.delete("/history")
def clear_history():
    with get_db_connection() as conn:
        cursor = conn.execute("DELETE FROM analysis_history")
        deleted_count = cursor.rowcount

    return {
        "cleared": True,
        "deleted_count": deleted_count,
    }


@app.get("/models/metrics")
def get_model_metrics():
    return MODEL_METRICS
