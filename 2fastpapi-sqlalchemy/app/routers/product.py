from uuid import UUID 
from fastapi import APIRouter,HTTPException,status, Depends

from app.schemas.product import ProductRequest,ProductUpdate, ProductResponse
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.models.product import Product


router = APIRouter(prefix="/products")

@router.post("/", response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
def create_product(request: ProductRequest, db: Session=Depends(get_db)):
    product = Product(**request.model_dump())
    db.add(product)
    db.commit()
    db.refresh(product)
    return product

@router.get("/", response_model=list[ProductResponse])
def get_products(db: Session=Depends(get_db)):
    return db.query(Product).all()

@router.get("/{product_id}", response_model=ProductResponse)
def get_product(product_id: UUID, db: Session=Depends(get_db)): 
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    return product

@router.put("/{product_id}", response_model=ProductResponse)
def update_product(product_id: UUID, request: ProductUpdate, db: Session=Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    for key, value in request.model_dump().items():
        if value is not None:
            setattr(product, key, value)
    db.commit()
    db.refresh(product)
    return product

@router.delete("/{product_id}", status_code=status.HTTP_200_OK)
def delete_product(product_id: UUID, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found",
        )
    db.delete(product)
    db.commit()
    return {
        "message": "Product deleted successfully",
        "id": str(product_id),
    }


