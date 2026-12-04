from pydantic import BaseModel


class ProductBase(BaseModel):

    name: str
    description: str
    price: int


class ProductCreate(ProductBase):
    pass


class ProductUpdate(ProductBase):
    pass


class ProductUpdatePartial(ProductUpdate):
    name: str | None = None
    price: int | None = None
    description: str | None = None


class Product(ProductBase):

    id: int
