from pydantic import BaseModel

class UserCreate(BaseModel):
    email : str
    password : str
    org_name: str

class UserResponse(BaseModel):
    id : int
    email : str
    role : str
    
    class Config:
        from_attributes = True
