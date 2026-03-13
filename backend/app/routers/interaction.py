"""Interaction CRUD and enrichment endpoints."""
from typing import List, Optional
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, Query, BackgroundTasks
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.interaction import Interaction
from app.models.hcp import HCP
from app.schemas.interaction import InteractionCreate, InteractionUpdate, InteractionInDB, EnrichmentResult
from app.services.llm_service import LLMService

router = APIRouter(prefix="/interactions", tags=["Interactions"])

@router.get("/", response_model=List[InteractionInDB])
async def list_interactions(
    hcp_id: Optional[int] = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db)
):
    query = db.query(Interaction)
    if hcp_id:
        query = query.filter(Interaction.hcp_id == hcp_id)
    return query.order_by(Interaction.interaction_date.desc()).offset(skip).limit(limit).all()

@router.post("/", response_model=InteractionInDB, status_code=201)
async def create_interaction(
    interaction: InteractionCreate,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):
    hcp = db.query(HCP).filter(HCP.id == interaction.hcp_id).first()
    if not hcp:
        raise HTTPException(status_code=404, detail="HCP not found")
    db_interaction = Interaction(**interaction.model_dump())
    db.add(db_interaction)
    db.commit()
    db.refresh(db_interaction)
    if db_interaction.raw_notes:
        background_tasks.add_task(enrich_interaction_task, db_interaction.id, db_interaction.raw_notes)
    return db_interaction

@router.post("/{interaction_id}/enrich", response_model=EnrichmentResult)
async def enrich_interaction(interaction_id: int, db: Session = Depends(get_db)):
    interaction = db.query(Interaction).filter(Interaction.id == interaction_id).first()
    if not interaction:
        raise HTTPException(status_code=404, detail="Interaction not found")
    if not interaction.raw_notes:
        raise HTTPException(status_code=400, detail="No notes to enrich")
    llm_service = LLMService()
    result = await llm_service.enrich_interaction(interaction.raw_notes)
    interaction.summary = result.summary
    interaction.sentiment = result.sentiment
    interaction.sentiment_score = result.sentiment_score
    interaction.key_topics = result.key_topics
    interaction.ai_processed = datetime.utcnow()
    db.commit()
    return result

async def enrich_interaction_task(interaction_id: int, notes: str):
    from app.database import SessionLocal
    db = SessionLocal()
    try:
        interaction = db.query(Interaction).filter(Interaction.id == interaction_id).first()
        if interaction:
            llm_service = LLMService()
            result = await llm_service.enrich_interaction(notes)
            interaction.summary = result.summary
            interaction.sentiment = result.sentiment
            interaction.sentiment_score = result.sentiment_score
            interaction.ai_processed = datetime.utcnow()
            db.commit()
    finally:
        db.close()
