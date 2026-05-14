from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Numeric, Text
from datetime import datetime
from app.db.database import Base


class StockMovement(Base):
    __tablename__ = "stock_movements"

    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("produtos.id"), nullable=False, index=True)
    type = Column(String(20), nullable=False)  # "in" or "out"
    quantity = Column(Integer, nullable=False)
    unit_price = Column(Numeric(10, 2), nullable=True)
    notes = Column(Text, nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow, index=True)