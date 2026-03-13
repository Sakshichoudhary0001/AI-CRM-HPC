"""Tool 4: Schedule follow-up."""
from datetime import datetime, timedelta
from typing import Dict, Any
from sqlalchemy.orm import Session
from app.models.followup import FollowUp
from app.models.hcp import HCP

async def schedule_followup_tool(db: Session, args: Dict[str, Any]) -> Dict[str, Any]:
    hcp_id = args.get("hcp_id")
    if not hcp_id:
        return {"error": "HCP ID is required"}
    hcp = db.query(HCP).filter(HCP.id == hcp_id).first()
    if not hcp:
        return {"error": f"HCP {hcp_id} not found"}
    scheduled_date = datetime.utcnow() + timedelta(days=args.get("days_from_now", 7))
    followup = FollowUp(
        hcp_id=hcp_id,
        followup_type=args.get("followup_type", "call"),
        scheduled_date=scheduled_date,
        notes=args.get("notes"),
        priority=args.get("priority", "medium")
    )
    db.add(followup)
    db.commit()
    db.refresh(followup)
    return {"followup_id": followup.id, "scheduled_date": scheduled_date.isoformat(), "message": f"Follow-up scheduled with {hcp.first_name} {hcp.last_name}"}
