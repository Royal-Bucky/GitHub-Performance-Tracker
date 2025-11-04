from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import crud
import models
import schemas
import github_utils
from database import engine, SessionLocal

models.Base.metadata.create_all(bind=engine)  # type: ignore

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:9
    db.close()

# Existing POST route
@app.post("/developer", response_model=schemas.DeveloperOut)
def create_developer(dev: schemas.DeveloperCreate, db: Session = Depends(get_db)):
    return crud.create_developer(db, dev.username)

# ✅ NEW: Retrieve from database
@app.get("/developer/{username}", response_model=schemas.DeveloperOut)
def get_developer(username: str, db: Session = Depends(get_db)):
    developer = db.query(models.Developer).filter(models.Developer.username == username).first()
    if not developer:
        raise HTTPException(status_code=404, detail="Developer not found")
    return developer

# ✅ NEW: Fetch directly from GitHub API (does NOT store in DB)
@app.get("/fetch/{username}", response_model=schemas.DeveloperOut)
def fetch_from_github(username: str):
    try:
        data = github_utils.fetch_github_data(username)
        return {
            "username": username,
            "followers": data["followers"],
            "public_repos": data["public_repos"],
            "score": data["score"]
        }
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))
