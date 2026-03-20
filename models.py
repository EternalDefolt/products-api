from pydantic import BaseModel, Field
from typing import Optional


class ProductCreate(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    price: int = Field(ge=0)
    in_stock: bool = True


# модель ответа — то что отдаем клиенту
class ProductResponse(BaseModel):
    id: int
    name: str
    price: int
    in_stock: bool
