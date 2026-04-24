from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from sqlalchemy.orm import Session
from decimal import Decimal
from typing import List, Optional, Literal
from app.schemas.product import ProductCreate, ProductUpdate, ProductResponse
from app.controllers import product_controller
from app.security.jwt_handler import get_current_admin
from app.database.session import get_db
from fastapi.security import APIKeyCookie

cookie_scheme = APIKeyCookie(name="auth_token", auto_error=False)

router = APIRouter(
    prefix="/api/v1/admin",
    tags=["Admin"],
)


@router.get(
    "/products",
    response_model=List[ProductResponse],
    summary="List products (Admin)",
    description="Lists all products, including inactive ones. Requires authentication.",
    responses={
        200: {"description": "Listod products"},
        401: {"description": "Not authenticated"},
        403: {"description": "Not authorized"},
    },
)
async def list_all_products(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
    include_inactive: bool = True,
    min_price: Optional[Decimal] = None,
    max_price: Optional[Decimal] = None,
    search: Optional[str] = None,
    sort_by: Optional[
        Literal["price_asc", "price_desc", "name_asc", "newest", "oldest"]
    ] = "newest",
    current_admin: dict = Depends(get_current_admin),
):

    raw_id = current_admin.get("sub")

    if raw_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User ID not found in token",
        )

    return product_controller.get_products(
        db,
        skip=skip,
        limit=limit,
        include_inactive=include_inactive,
        min_price=min_price,
        max_price=max_price,
        search=search,
        sort_by=sort_by,
    )


@router.post(
    "/products",
    response_model=ProductResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a product (admin)",
    description="Create a new product. Requires administrator authentication.",
    responses={
        201: {
            "description": "Product created successfully",
            "content": {
                "application/json": {
                    "example": {
                        "id": 1,
                        "name": "Laptop HP Pavilion",
                        "description": "Laptop 15.6 inches",
                        "price": 799.99,
                        "stock": 50,
                        "image_url": None,
                        "is_active": True,
                        "created_at": "2024-01-15T10:30:00Z",
                        "updated_at": "2024-01-15T10:30:00Z",
                    }
                }
            },
        },
        401: {"description": "Not authenticated"},
        403: {"description": "No authorized (not admin)"},
        422: {"description": "Invalid data"},
    },
)
async def create_product(
    product: ProductCreate,
    db: Session = Depends(get_db),
    current_admin: dict = Depends(get_current_admin),
):
    raw_id = current_admin.get("sub")

    if raw_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User ID not found in token",
        )

    admin_id = int(raw_id)

    return product_controller.create(db, product, creator_id=admin_id)


@router.get(
    "/products/{product_id}",
    response_model=ProductResponse,
    summary="Get a product by ID (admin)",
    description="Get a product including inactive. Requires authentication.",
    responses={
        200: {"description": "Product found"},
        401: {"description": "Not authenticated"},
        404: {"description": "Product not found"},
    },
)
async def get_product_admin(
    product_id: int,
    db: Session = Depends(get_db),
    current_admin: dict = Depends(get_current_admin),
):
    raw_id = current_admin.get("sub")

    if raw_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User ID not found in token",
        )

    product = product_controller.get_one(db, product_id, include_inactive=True)
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Producto no encontrado"
        )
    return product


@router.put(
    "/products/{product_id}",
    response_model=ProductResponse,
    summary="Updates product (Admin)",
    description="Updates an existing product. Requires administrator authentication.",
    responses={
        200: {
            "description": "Product updated",
            "content": {
                "application/json": {
                    "example": {
                        "id": 1,
                        "name": "Laptop HP Pavilion Gaming",
                        "description": "Laptop gaming 15.6 inches",
                        "price": 899.99,
                        "stock": 45,
                        "image_url": "/uploads/laptop-hp.jpg",
                        "is_active": True,
                        "created_at": "2024-01-15T10:30:00Z",
                        "updated_at": "2024-01-16T14:20:00Z",
                    }
                }
            },
        },
        401: {"description": "Not authenticated"},
        403: {"description": "Not authorized"},
        404: {"description": "Product not found"},
    },
)

async def update_product(
    product_id: int,
    product: ProductUpdate,
    db: Session = Depends(get_db),
    current_admin: dict = Depends(get_current_admin),
):

    existing_product = product_controller.get_one(db, product_id, include_inactive=True)
    if not existing_product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Producto no encontrado incluso en archivos inactivos",
        )
    return product_controller.update(db, product_id, product)


@router.delete(
    "/products/{product_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete product (Admin)",
    description="Removes a product from the catalog. Requires administrator authentication.",
    responses={
        204: {"description": "Product removed"},
        401: {"description": "Not authenticated"},
        403: {"description": "Not authorized"},
        404: {"description": "Product not found"},
    },
)
async def delete_product(
    product_id: int,
    db: Session = Depends(get_db),
    current_admin: dict = Depends(get_current_admin),
):
    product_controller.deactivate(db, product_id)


@router.post(
    "/products/{product_id}/image",
    response_model=ProductResponse,
    summary="Upload product image (Admin)",
    description="Upload or update a product image. Requires authentication.",
    responses={
        200: {
            "description": "Image successfully uploaded",
            "content": {
                "application/json": {
                    "example": {
                        "id": 1,
                        "name": "Laptop HP",
                        "image_url": "/uploads/products/1/laptop.jpg",
                        "...": "...",
                    }
                }
            },
        },
        400: {"description": "Invalid file"},
        401: {"description": "Not authenticated"},
        413: {"description": "Very large file (max 5MB)"},
    },
)
async def upload_product_image(
    product_id: int,
    file: UploadFile = File(..., description="Product image (JPG, PNG, WebP)"),
    db: Session = Depends(get_db),
    current_admin: dict = Depends(get_current_admin),
):

    raw_id = current_admin.get("sub")

    if raw_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User ID not found in token",
        )

    return product_controller.upload_image(db, product_id, file)
