from pydantic import BaseModel, Field

class OrderIn(BaseModel):
    items: list[str]
    total: float = Field(gt=0)

class OrderOut(BaseModel):
    id: int
    total_with_tax: float