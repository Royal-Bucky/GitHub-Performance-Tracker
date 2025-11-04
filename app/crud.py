from sqlalchemy.orm import Session
import models
import schemas
import github_utils

def create_developer(db: Session, username: str):
    data = github_utils.fetch_github_data(username)
    developer = models.Developer(
        username=username,
        followers=data["followers"],
        public_repos=data["public_repos"],
        score=data["score"]
    )
    db.add(developer)
    db.commit()
    db.refresh(developer)
    return developer
