"""FastAPI main application."""
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.database import init_db, SessionLocal
from app.routers import hcp, interaction, agent
from app.models.hcp import HCP

def seed_sample_data():
    """Add sample HCPs if database is empty."""
    db = SessionLocal()
    try:
        if db.query(HCP).count() == 0:
            sample_hcps = [
                HCP(first_name="Sarah", last_name="Smith", title="Dr.", specialty="Oncology", 
                    institution="City Medical Center", email="sarah.smith@citymed.com"),
                HCP(first_name="John", last_name="Patel", title="Dr.", specialty="Cardiology",
                    institution="Heart Care Hospital", email="john.patel@heartcare.com"),
                HCP(first_name="Emily", last_name="Chen", title="Dr.", specialty="Neurology",
                    institution="Brain & Spine Institute", email="emily.chen@brainspine.com"),
                HCP(first_name="Michael", last_name="Johnson", title="Dr.", specialty="Oncology",
                    institution="Cancer Research Center", email="m.johnson@cancerresearch.com"),
                HCP(first_name="Priya", last_name="Sharma", title="Dr.", specialty="Dermatology",
                    institution="SkinCare Clinic", email="priya.sharma@skincare.com"),
            ]
            db.add_all(sample_hcps)
            db.commit()
            print("✓ Sample HCPs added to database")
    finally:
        db.close()

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    seed_sample_data()
    yield

app = FastAPI(
    title="AI-First CRM - HCP Module",
    description="Healthcare Professional interaction management with AI",
    version="1.0.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(hcp.router, prefix="/api")
app.include_router(interaction.router, prefix="/api")
app.include_router(agent.router, prefix="/api")

@app.get("/")
async def root():
    return {"message": "AI-First CRM HCP Module API", "status": "healthy"}

@app.get("/health")
async def health():
    return {"status": "healthy"}
