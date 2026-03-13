"""Tool 2: Edit existing interactions."""
from datetime import datetime
from typing import Dict, Any
from sqlalchemy.orm import Session
from app.models.interaction import Interaction

async def edit_interaction_tool(db: Session, args: Dict[str, Any]) -> Dict[str, Any]:
    interaction_id = args.get("interaction_id")
    if not interaction_id:
        return {"error": "Interaction ID is required"}
    interaction = db.query(Interaction).filter(Interaction.id == interaction_id).first()
    if not interaction:
        return {"error": f"Interaction {interaction_id} not found"}
    for field in ["raw_notes", "summary", "interaction_type"]:
        if field in args:
            setattr(interaction, field, args[field])
    interaction.updated_at = datetime.utcnow()
    db.commit()
    return {"interaction_id": interaction_id, "message": "Interaction updated"}
