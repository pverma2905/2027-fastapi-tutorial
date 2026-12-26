from fastapi import APIRouter
from app.schemas.product import ProductRequest, ProductResponse
from app.data.products import products
router = APIRouter(
    prefix="/products"
)



@router.post("")
def create_product(product:ProductRequest):
    products.append(product.model_dump())
    return {"message":"Product created successfully", "product":product}

@router.get("", response_model=list[ProductResponse])
def get_products():
    return products

@router.get("/{product_id}")
def get_product_by_id(product_id:int):
    return {"message":"Product fetched successfully", "product_id":product_id}

@router.put("/{product_id}")
def update_product(product_id:int):
    return {"message":"Product updated successfully", "product_id":product_id}

@router.delete("/{product_id}")
def delete_product(product_id:int):
    return {"message":"Product deleted successfully", "product_id":product_id}