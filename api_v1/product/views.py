from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from . import crud
from .schemas import Product, ProductUpdate, ProductCreate, ProductUpdatePartial
from core.models.db_helper import db_helper
from .dependens import product_by_id

router = APIRouter(tags=["Product"])


@router.get("/", response_model=list[Product])
async def get_products(session: AsyncSession = Depends(db_helper.session_dependency)):
    return await crud.get_products(session=session)


@router.post("/", response_model=Product)
async def create_product(
    product_in: ProductCreate,
    session: AsyncSession = Depends(db_helper.session_dependency),
):
    return await crud.create_product(session=session, product_in=product_in)


@router.get("/{product_id}", response_model=Product)
async def get_product(
    product: Product = Depends(product_by_id),
):
    return product


@router.put("/{product_id}", response_model=Product)
async def update_product(
    product_update: ProductUpdate,
    session: AsyncSession = Depends(db_helper.session_dependency),
    product: ProductUpdate = Depends(product_by_id),
):
    return await crud.update_product(
        session=session,
        product=product,
        product_update=product_update,
    )


@router.patch("/{product_id}", response_model=Product)
async def update_product(
    product_update: ProductUpdatePartial,
    session: AsyncSession = Depends(db_helper.session_dependency),
    product: ProductUpdate = Depends(product_by_id),
    partial: bool = True,
):
    return await crud.update_product(
        session=session,
        product=product,
        product_update=product_update,
        partial=partial,
    )


@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_product(
    session: AsyncSession = Depends(db_helper.session_dependency),
    product: Product = Depends(product_by_id),
):
    return await crud.delete_product(session=session, product=product)
