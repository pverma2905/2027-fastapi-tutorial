from pydantic import BaseModel, Field

class ProductRequest(BaseModel):
    name: str=Field(min_length=1, max_length=10)
    price: float=Field(gt=0)
    quantity: int=Field(gt=0)


class ProductResponse(BaseModel):
    id: int
    name: str
    price: float
    quantity: int
   