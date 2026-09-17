import uuid
from datetime import date, datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict
from app.models.enums import ProductType

class ProductBase(BaseModel):
    name: str
    product_code: str
    product_type: ProductType
    dosage_form: Optional[str] = None
    strength: Optional[str] = None

class ProductCreate(ProductBase):
    pass
class ProductOut(ProductBase):
    model_config = ConfigDict(from_attributes=True)
    id: uuid.UUID
    created_at: datetime

class BatchBase(BaseModel):
    batch_number: str
    product_id: uuid.UUID
    manufacture_date: Optional[date] = None
    expiry_date: Optional[date] = None
    quantity_manufactured: Optional[str] = None

class BatchCreate(BatchBase):
    pass


class BatchOut(BatchBase):
    model_config = ConfigDict(from_attributes=True)
    id: uuid.UUID
 


