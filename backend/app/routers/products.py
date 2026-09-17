from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.product import Product, Batch
from app.schemas.product import ProductCreate, ProductOut, BatchCreate, BatchOut

router = APIRouter(prefix="/products", tags=["products"])


@router.post("", response_model=ProductOut)
def create_product(payload: ProductCreate, db: Session = Depends(get_db)):
    product = Product(**payload.model_dump())
    db.add(product)
    db.commit()
    db.refresh(product)
    return product


@router.get("", response_model=list[ProductOut])
def list_products(db: Session = Depends(get_db)):
    return db.query(Product).order_by(Product.name).all()


@router.get("/{product_id}", response_model=ProductOut)
def get_product(product_id: str, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@router.post("/{product_id}/batches", response_model=BatchOut)
def create_batch(product_id: str, payload: BatchCreate, db: Session = Depends(get_db)):
    if str(payload.product_id) != product_id:
        raise HTTPException(status_code=400, detail="product_id mismatch")
    batch = Batch(**payload.model_dump())
    db.add(batch)
    db.commit()
    db.refresh(batch)
    return batch


@router.get("/{product_id}/batches", response_model=list[BatchOut])
def list_batches(product_id: str, db: Session = Depends(get_db)):
    return db.query(Batch).filter(Batch.product_id == product_id).all()