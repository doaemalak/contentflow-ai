"""Backend FastAPI de la démo ContentFlow AI.

Lancer depuis le dossier demo/ :  uvicorn app:app --port 8765
LLM local : Ollama (ollama pull qwen2.5:7b). Sans Ollama, la démo passe en mode démo.
Forcer le mode démo :             $env:CONTENTFLOW_MOCK="1"; uvicorn app:app --port 8765
"""
import csv
import json
import threading
import uuid
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).parent / ".env")

from fastapi import FastAPI, HTTPException  # noqa: E402
from fastapi.responses import FileResponse  # noqa: E402
from fastapi.staticfiles import StaticFiles  # noqa: E402
from pydantic import BaseModel  # noqa: E402

import pipeline  # noqa: E402
from rag import BrandVoiceRAG  # noqa: E402

HERE = Path(__file__).parent
DRAFTS = HERE / "drafts.csv"
FIELDS = ["id", "date", "sujet", "reseau", "contenu", "statut"]
lock = threading.Lock()

rag = BrandVoiceRAG()
gen = pipeline.Generator(rag)
app = FastAPI(title="ContentFlow AI")
app.mount("/static", StaticFiles(directory=HERE / "static"), name="static")


def read_drafts() -> list[dict]:
    if not DRAFTS.exists():
        return []
    with DRAFTS.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write_drafts(rows: list[dict]):
    with DRAFTS.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)


class GenerateIn(BaseModel):
    input: str


class StatusIn(BaseModel):
    statut: str  # "validé" ou "rejeté"


@app.get("/")
def index():
    return FileResponse(HERE / "static" / "index.html")


@app.get("/api/info")
def info():
    return {"mock": pipeline.MOCK, "model": pipeline.MODEL}


@app.post("/api/generate")
def generate(body: GenerateIn):
    if not body.input.strip():
        raise HTTPException(400, "Entrée vide.")
    try:
        out = gen.generate_all(body.input)
    except Exception as e:
        raise HTTPException(502, f"Échec de la génération : {e}")
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    sujet = out["source"].split("\n")[0][:80]
    with lock:
        rows = read_drafts()
        for net, r in out["results"].items():
            r["id"] = uuid.uuid4().hex[:8]
            rows.append({"id": r["id"], "date": now, "sujet": sujet, "reseau": net,
                         "contenu": json.dumps(r["draft"], ensure_ascii=False), "statut": "brouillon"})
        write_drafts(rows)
    return out


@app.post("/api/drafts/{draft_id}/regenerate")
def regenerate(draft_id: str, body: GenerateIn):
    with lock:
        rows = read_drafts()
        row = next((r for r in rows if r["id"] == draft_id), None)
    if not row:
        raise HTTPException(404, "Brouillon introuvable.")
    source = pipeline.fetch_source(body.input)
    r = gen.generate_one(row["reseau"], source, source[:500])
    with lock:
        rows = read_drafts()
        for x in rows:
            if x["id"] == draft_id:
                x["contenu"] = json.dumps(r["draft"], ensure_ascii=False)
                x["statut"] = "brouillon"
        write_drafts(rows)
    r["id"] = draft_id
    return r


@app.post("/api/drafts/{draft_id}/status")
def set_status(draft_id: str, body: StatusIn):
    if body.statut not in ("validé", "rejeté", "brouillon"):
        raise HTTPException(400, "Statut inconnu.")
    with lock:
        rows = read_drafts()
        if not any(r["id"] == draft_id for r in rows):
            raise HTTPException(404, "Brouillon introuvable.")
        for r in rows:
            if r["id"] == draft_id:
                r["statut"] = body.statut
        write_drafts(rows)
    return {"ok": True}


@app.get("/api/drafts")
def list_drafts():
    return list(reversed(read_drafts()))[:30]
