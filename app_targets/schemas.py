from pydantic import BaseModel

class TargetBase(BaseModel):
    name: str
    url_or_ip: str

class TargetCreate(TargetBase):
    pass

class TargetResponse(TargetBase):
    id: int

    class Config:
        from_attributes = True