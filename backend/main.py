from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.events import Event

app = FastAPI(title="Analytics API", version="1.0.0")

@app.get("/health")
def health(db: Session = Depends(get_db)):
    db.execute(__import__("sqlalchemy").text("SELECT 1"))
    return {"status": "ok", "database": "connected"}

@app.post("/api/v1/events")
def create_event(payload: dict, db: Session = Depends(get_db)):
    event = Event(
        type=payload.get("type"),
        user_id=payload.get("user_id"),
        properties=payload.get("properties", {})
    )
    db.add(event)
    db.commit()
    db.refresh(event)
    return {"id": str(event.id), "type": event.type}