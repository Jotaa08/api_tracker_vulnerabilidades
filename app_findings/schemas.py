from pydantic import BaseModel

class FindingBase(BaseModel):
    title: str
    severity: str
    target_id: int

class FindingCreate(FindingBase):
    pass

class FindingResponse(FindingBase):
    id: int

    class Config:
        from_attributes = True