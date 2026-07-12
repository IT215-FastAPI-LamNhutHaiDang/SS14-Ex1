from pydantic import BaseModel, Field, ConfigDict


class ProductCreate(BaseModel):
    name: str = Field(
        min_length=1,
        max_length=100
    )

    price: float = Field(
        gt=0
    )


class ProductUpdate(BaseModel):
    name: str = Field(
        min_length=1,
        max_length=100
    )

    price: float = Field(
        gt=0
    )


class ProductResponse(BaseModel):
    id: int
    name: str
    price: float

    model_config = ConfigDict(
        from_attributes=True
    )