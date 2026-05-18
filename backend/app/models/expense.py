from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from datetime import datetime
from app.db.database import Base

class Expense(Base):
    __tablename__ = "expenses"

    id = Column(Integer, primary_key=True, index=True)

    group_id = Column(Integer, ForeignKey("groups.id"))
    payer_id = Column(Integer, ForeignKey("users.id"))

    amount_paise = Column(Integer, nullable=False)

    description = Column(String)
    
    currency = Column(String, default="INR")
    
    created_at = Column(DateTime, default=datetime.utcnow)