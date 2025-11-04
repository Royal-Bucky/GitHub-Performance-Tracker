from pydantic import BaseModel

class DeveloperBase(BaseModel):
    username: str

class DeveloperCreate(DeveloperBase):
    pass

class DeveloperOut(DeveloperBase):
    followers: int
    public_repos: int
    score: int

    class Config:
        orm_mode = True
