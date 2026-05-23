from fastapi import FastAPI, Depends, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from sqlalchemy import text
from app.db.database import get_db, engine
from app.models import models
from sentence_transformers import SentenceTransformer

print("Loading AI model for Semantic Search...")
search_model = SentenceTransformer('all-MiniLM-L6-v2')

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Research Commons API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Knowledge Graph Engine is running. API active."}

@app.get("/health")
def health_check(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {"status": "healthy", "database": "connected successfully"}
    except Exception as e:
        return {"status": "unhealthy", "database": str(e)}

# ==========================================
# AUTHENTICATION ROUTES
# ==========================================

ORCID_CLIENT_ID = "YOUR_FUTURE_CLIENT_ID"
ORCID_REDIRECT_URI = "http://localhost:8000/auth/callback"

@app.get("/auth/orcid")
def login_orcid():
    # In production, this redirects the user to the real ORCID login screen.
    # For local testing, we will bypass the actual ORCID redirect and go straight to our callback.
    
    # orcid_auth_url = f"https://orcid.org/oauth/authorize?client_id={ORCID_CLIENT_ID}&response_type=code&scope=/authenticate&redirect_uri={ORCID_REDIRECT_URI}"
    # return RedirectResponse(url=orcid_auth_url)
    
    # DEV BYPASS: Simulate a successful login redirecting back to our server
    return RedirectResponse(url=f"{ORCID_REDIRECT_URI}?code=mock_auth_code_123")

@app.get("/auth/callback")
def orcid_callback(code: str, db: Session = Depends(get_db)):
    # In production, you exchange the 'code' for a real ORCID iD via an API request.
    # Here, we mock the verified data payload.
    
    mock_orcid_id = "0000-0000-0000-0001"
    mock_name = "Jayanth Ramakrishnan"
    mock_affiliation = "Singularity Advanced Student Research Lab"
    
    # 1. Check if the user already exists in your local graph
    user = db.query(models.User).filter(models.User.orcid_id == mock_orcid_id).first()
    
    # 2. If it's their first time logging in, create their verified profile
    if not user:
        user = models.User(
            orcid_id=mock_orcid_id,
            full_name=mock_name,
            affiliation=mock_affiliation,
            career_stage="Undergraduate Researcher",
            trust_score=1.0
        )
        db.add(user)
        db.commit()
        db.refresh(user)
        
    # 3. Redirect the user into the main application feed
    # (In a real app, you would set a secure JWT cookie here)
    return RedirectResponse(url=f"http://localhost:3000/feed?user_id={user.id}")


# Add this route to the bottom of backend/app/main.py

@app.get("/api/feed")
def get_feed(db: Session = Depends(get_db)):
    # Fetch the newest papers from the database
    papers = db.query(models.Work).order_by(models.Work.published_date.desc()).limit(10).all()
    
    feed_data = []
    for paper in papers:
        feed_data.append({
            "id": paper.id,
            "title": paper.title,
            "authors": "ArXiv Contributor",  # We will extract actual authors later
            "affiliation": "ArXiv Pre-print",
            "timeAgo": paper.published_date.strftime("%B %d, %Y") if paper.published_date else "Recently",
            "tags": ["AI/ML", "Quantitative"], 
            "plainEnglish": paper.abstract[:350] + "..." if paper.abstract else "No abstract available.",
            "signals": ["✅ Open Access", "📄 Full Text Extracted"],
            "matchScore": "New Arrival",
            "doi": paper.doi
        })
        
    return {"feed": feed_data}


@app.get("/api/search")
def semantic_search(q: str, db: Session = Depends(get_db)):
    # 1. Convert the user's text thought into a 384-dimensional mathematical vector
    query_vector = search_model.encode(q).tolist()
    
    # 2. Use pgvector's Cosine Distance operator (<=>) to find the mathematically closest papers
    papers = db.query(models.Work).order_by(
        models.Work.abstract_embedding.cosine_distance(query_vector)
    ).limit(10).all()
    
    feed_data = []
    for paper in papers:
        feed_data.append({
            "id": paper.id,
            "title": paper.title,
            "authors": "ArXiv Contributor",
            "affiliation": "ArXiv Pre-print",
            "timeAgo": paper.published_date.strftime("%B %d, %Y") if paper.published_date else "Recently",
            "tags": ["Semantic Match", "AI/ML"], 
            "plainEnglish": paper.abstract[:350] + "..." if paper.abstract else "No abstract available.",
            "signals": ["✅ Open Access", "📄 Full Text Extracted"],
            "matchScore": "High Math Similarity",
            "doi": paper.doi
        })
        
    return {"feed": feed_data}