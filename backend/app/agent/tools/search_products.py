"""Tool 5: Search products."""
from typing import Dict, Any
from sqlalchemy.orm import Session
from app.models.product import Product

async def search_products_tool(db: Session, args: Dict[str, Any]) -> Dict[str, Any]:
    query = db.query(Product).filter(Product.is_active == True)
    search_term = args.get("query") or args.get("text", "")
    if search_term:
        query = query.filter(
            (Product.name.ilike(f"%{search_term}%")) |
            (Product.generic_name.ilike(f"%{search_term}%"))
        )
    products = query.limit(10).all()
    return {
        "products": [{"id": p.id, "name": p.name, "category": p.category} for p in products],
        "count": len(products)
    }
