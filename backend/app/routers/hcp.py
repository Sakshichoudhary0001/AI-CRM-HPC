"""HCP CRUD endpoints."""
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.hcp import HCP
from app.schemas.hcp import HCPCreate, HCPUpdate, HCPInDB

router = APIRouter(prefix="/hcps", tags=["HCPs"])

@router.get("/", response_model=List[HCPInDB])
async def list_hcps(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    search: Optional[str] = None,
    db: Session = Depends(get_db)
):
    query = db.query(HCP)
    if search:
        query = query.filter(
            (HCP.first_name.ilike(f"%{search}%")) |
            (HCP.last_name.ilike(f"%{search}%"))
        )
    return query.offset(skip).limit(limit).all()

@router.get("/{hcp_id}", response_model=HCPInDB)
async def get_hcp(hcp_id: int, db: Session = Depends(get_db)):
    hcp = db.query(HCP).filter(HCP.id == hcp_id).first()
    if not hcp:
        raise HTTPException(status_code=404, detail="HCP not found")
    return hcp

@router.post("/", response_model=HCPInDB, status_code=201)
async def create_hcp(hcp: HCPCreate, db: Session = Depends(get_db)):
    db_hcp = HCP(**hcp.model_dump())
    db.add(db_hcp)
    db.commit()
    db.refresh(db_hcp)
    return db_hcp

@router.put("/{hcp_id}", response_model=HCPInDB)
async def update_hcp(hcp_id: int, hcp: HCPUpdate, db: Session = Depends(get_db)):
    db_hcp = db.query(HCP).filter(HCP.id == hcp_id).first()
    if not db_hcp:
        raise HTTPException(status_code=404, detail="HCP not found")
    for field, value in hcp.model_dump(exclude_unset=True).items():
        setattr(db_hcp, field, value)
    db.commit()
    db.refresh(db_hcp)
    return db_hcp

@router.delete("/{hcp_id}", status_code=204)
async def delete_hcp(hcp_id: int, db: Session = Depends(get_db)):
    db_hcp = db.query(HCP).filter(HCP.id == hcp_id).first()
    if not db_hcp:
        raise HTTPException(status_code=404, detail="HCP not found")
    db.delete(db_hcp)
    db.commit()
