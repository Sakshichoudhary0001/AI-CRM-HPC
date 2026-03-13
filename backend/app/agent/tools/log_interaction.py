"""Tool 1: Log new interactions."""
from datetime import datetime
from typing import Dict, Any
from sqlalchemy.orm import Session
from app.models.interaction import Interaction
from app.models.hcp import HCP

async def log_interaction_tool(db: Session, args: Dict[str, Any]) -> Dict[str, Any]:
    hcp_id = args.get("hcp_id")
    if not hcp_id:
        return {"error": "HCP ID is required"}
    hcp = db.query(HCP).filter(HCP.id == hcp_id).first()
    if not hcp:
        return {"error": f"HCP with ID {hcp_id} not found"}
    interaction = Interaction(
        hcp_id=hcp_id,
        interaction_type=args.get("interaction_type", "other"),
        interaction_date=datetime.utcnow(),
        raw_notes=args.get("text") or args.get("raw_notes")
    )
    db.add(interaction)
    db.commit()
    db.refresh(interaction)
    return {"interaction_id": interaction.id, "message": f"Logged interaction with {hcp.first_name} {hcp.last_name}"}
