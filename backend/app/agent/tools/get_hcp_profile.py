"""Tool 3: Get HCP profile."""
from typing import Dict, Any
from sqlalchemy.orm import Session
from app.models.hcp import HCP
from app.models.interaction import Interaction

async def get_hcp_profile_tool(db: Session, args: Dict[str, Any]) -> Dict[str, Any]:
    hcp_id = args.get("hcp_id")
    if not hcp_id:
        return {"error": "HCP ID is required"}
    hcp = db.query(HCP).filter(HCP.id == hcp_id).first()
    if not hcp:
        return {"error": f"HCP {hcp_id} not found"}
    interactions = db.query(Interaction).filter(Interaction.hcp_id == hcp_id).all()
    return {
        "name": f"{hcp.first_name} {hcp.last_name}",
        "specialty": hcp.specialty,
        "institution": hcp.institution,
        "total_interactions": len(interactions),
        "notes": hcp.notes
    }
