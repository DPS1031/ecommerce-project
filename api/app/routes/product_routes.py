from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from decimal import Decimal
from typing import List, Optional, Literal
from app.schemas.product import ProductResponse, ProductCreate, ProductUpdate
from app.controllers import product_controller
from app.database.session import get_db
from app.security.jwt_handler import get_current_admin


router = APIRouter(
    prefix="/api/v1/products",
    tags=["Products (Public)"],
)


@router.get(
    "",
    response_model=List[ProductResponse],
    summary="List products",
    description="Get all the actives products. Endpoint public",
    responses={
        200: {
            "description": "Product list",
            "content": {
                "application/json": {
                    "example": [
                        {
                            "id": 1,
                            "name": "Laptop HP",
                            "price": 799.99,
                            "description": "Laptop HP 15 inches",
                            "image_url": "/uploads/laptop.jpg",
                            "stock": 50,
                            "is_active": True,
                        }
                    ]
                }
            },
        }
    },
)
async def list_products(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
    min_price: Optional[Decimal] = None,
    max_price: Optional[Decimal] = None,
    search: Optional[str] = None,
    sort_by: Optional[
        Literal["price_asc", "price_desc", "name_asc", "newest", "oldest"]
    ] = "newest",
):
    return product_controller.get_products(
        db,
        skip=skip,
        limit=limit,
        min_price=min_price,
        max_price=max_price,
        search=search,
        sort_by=sort_by,
    )


@router.get(
    "/{product_id}",
    response_model=ProductResponse,
    summary="Get a product by ID",
    description="Get a specific product by ID. Public endpoint.",
    responses={
        200: {
            "description": "Product found it",
            "content": {
                "application/json": {
                    "example": {
                        "id": 1,
                        "name": "Laptop HP",
                        "price": 799.99,
                        "description": "Laptop HP 15 pulgadas",
                        "image_url": "/uploads/laptop.jpg",
                    }
                }
            },
        },
        404: {"description": "Product not found"},
    },
)
async def get_product(product_id: int, db: Session = Depends(get_db)):
    product = product_controller.get_one(db, product_id)
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Product not found"
        )
    return product
