from pydantic import BaseModel, Field


class CreateItemInput(BaseModel):
    name: str = Field(..., min_length=1, max_length=200)
    description: str | None = None
    price: float | None = Field(None, ge=0)


class ItemOutput(BaseModel):
    id: str
    name: str
    description: str | None
    price: float | None
    created_at: str
    updated_at: str
