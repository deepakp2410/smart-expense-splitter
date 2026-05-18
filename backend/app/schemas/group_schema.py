from pydantic import BaseModel

class GroupCreate(BaseModel):
    name: str

class GroupResponse(GroupCreate):
    id: int

    class Config:
        #from_attributes = True
        orm_mode = True