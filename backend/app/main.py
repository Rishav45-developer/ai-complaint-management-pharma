from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import get_settings
from app.db.database import Base, engine
from app.routers import products, complaints, ai_copilot

settings = get_settings()

app = FastAPI(
    title="Pharma Customer Complaint Management System",
    description="AI-powered complaint intake, triage, investigation & CAPA tracking for API/FDF manufacturers.",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.FRONTEND_ORIGIN, "http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(products.router)
app.include_router(complaints.router)
app.include_router(ai_copilot.router)


@app.on_event("startup")
def on_startup():
    
    import app.models 
    Base.metadata.create_all(bind=engine)


@app.get("/health")
def health_check():
    return {"status": "ok"}