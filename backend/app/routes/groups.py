from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.group import Group
from app.schemas.group_schema import GroupCreate, GroupResponse

router = APIRouter(prefix="/groups", tags=["Groups"])

@router.post("/", response_model=GroupResponse)
def create_group(group: GroupCreate, db: Session = Depends(get_db)):

    db_group = Group(name=group.name)

    db.add(db_group)
    db.commit()
    db.refresh(db_group)

    return db_group


@router.get("/")
def get_groups(db: Session = Depends(get_db)):
    return db.query(Group).all()