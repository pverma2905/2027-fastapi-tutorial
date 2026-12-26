from pydantic import BaseModel, Field,ConfigDict
from uuid import UUID
from datetime import datetime
class ProductRequest(BaseModel):
    name: str = Field(..., min_length=1, max_length=150)
    description: str | None = None
    price: float = Field(..., gt=0)
    stock: int = Field(default=0, ge=0)
    is_active: bool = True

class ProductUpdate(ProductRequest):
    name: str | None = None
    description: str | None = None
    price: float | None = None
    stock: int | None = None
    is_active: bool | None = None

class ProductResponse(ProductRequest):
    id: UUID
    name: str = Field(..., min_length=1, max_length=150)
    description: str | None = None
    price: float = Field(..., gt=0)
    stock: int = Field(default=0, ge=0)
    is_active: bool = True
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
