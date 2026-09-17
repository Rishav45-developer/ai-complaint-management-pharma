import uuid
from datetime import date, datetime
from sqlalchemy import Column, String, Date, DateTime, Enum,ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.db.database import Base
from app.models.enums import ProductType

class Product(Base):
    __tablename__ = "products"

    id  = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(200), nullable=False)
    product_code = Column(String(50), unique=True, nullable=False)
    product_type = Column(Enum(ProductType), nullable=False)
    dosage_form = Column(String(100), nullable=True)   
    strength = Column(String(50), nullable=True)        
    created_at = Column(DateTime, default=datetime.utcnow)

    batches = relationship("Batch", back_populates="product")
    complaints = relationship("Complaint", back_populates="product")


class Batch(Base):
    __tablename__ = "batches"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    batch_number = Column(String(100), nullable=False, index=True)
    product_id = Column(UUID(as_uuid=True), ForeignKey("products.id"), nullable=False)
    manufacture_date = Column(Date, nullable=True)
    expiry_date = Column(Date, nullable=True)
    quantity_manufactured = Column(String(50), nullable=True)

    product = relationship("Product", back_populates="batches")
    complaints = relationship("Complaint", back_populates="batch")