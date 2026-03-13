"""Seed database with sample data."""
from app.database import SessionLocal, init_db
from app.models.hcp import HCP
from app.models.product import Product
from app.models.interaction import Interaction
from app.models.followup import FollowUp

def seed_database():
    init_db()
    db = SessionLocal()
    
    # Check if data already exists
    if db.query(HCP).count() > 0:
        print("Database already has data. Skipping seed.")
        db.close()
        return
    
    # Sample HCPs
    hcps = [
        HCP(
            first_name="Sarah", last_name="Smith", title="Dr.",
            specialty="Oncology", institution="City Medical Center",
            department="Cancer Research", email="sarah.smith@citymedical.com",
            phone="555-0101", preferred_contact_method="email"
        ),
        HCP(
            first_name="Michael", last_name="Johnson", title="Dr.",
            specialty="Cardiology", institution="Heart Health Hospital",
            department="Cardiac Care", email="m.johnson@hearthospital.com",
            phone="555-0102", preferred_contact_method="phone"
        ),
        HCP(
            first_name="Emily", last_name="Davis", title="Dr.",
            specialty="Neurology", institution="Brain & Spine Institute",
            department="Neuroscience", email="emily.davis@brainspine.org",
            phone="555-0103", preferred_contact_method="email"
        ),
        HCP(
            first_name="Raj", last_name="Sharma", title="Dr.",
            specialty="Oncology", institution="Cancer Treatment Center",
            department="Medical Oncology", email="raj.sharma@ctc.com",
            phone="555-0104", preferred_contact_method="email"
        ),
        HCP(
            first_name="Lisa", last_name="Chen", title="Dr.",
            specialty="Immunology", institution="University Hospital",
            department="Rheumatology", email="lisa.chen@unihospital.edu",
            phone="555-0105", preferred_contact_method="meeting"
        ),
    ]
    
    # Sample Products
    products = [
        Product(name="OncoBoost", category="Oncology", description="Advanced cancer treatment therapy"),
        Product(name="CardioShield", category="Cardiology", description="Heart protection medication"),
        Product(name="NeuroCalm", category="Neurology", description="Neurological disorder treatment"),
        Product(name="ImmunoPlus", category="Immunology", description="Immune system enhancement"),
    ]
    
    for hcp in hcps:
        db.add(hcp)
    
    for product in products:
        db.add(product)
    
    db.commit()
    print(f"Seeded {len(hcps)} HCPs and {len(products)} products.")
    db.close()

if __name__ == "__main__":
    seed_database()
