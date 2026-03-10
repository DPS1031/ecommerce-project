from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from decimal import Decimal
from app.models.product import Product
from typing import Optional, List
from app.schemas.product import ProductCreate, ProductUpdate
import shutil
import os
from fastapi import UploadFile


def get_products(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    include_inactive: bool = False,
    min_price: Optional[Decimal] = None,
    max_price: Optional[Decimal] = None,
    search: Optional[str] = None,
    sort_by: Optional[str] = "newest",

) -> List[Product]:

    query = db.query(Product)

    if not include_inactive:
        query = query.filter(Product.is_active == True)

    if min_price is not None:
        query = query.filter(Product.price >= min_price)

    if max_price is not None:
        query = query.filter(Product.price <= max_price)

    if search:
        query = query.filter(Product.name.ilike(f"%{search}%"))

    sort_options = {
        "price_asc": Product.price.asc(),
        "price_desc": Product.price.desc(),
        "name_asc": Product.name.asc(),
        "newest": Product.created_at.desc(),
        "oldest": Product.created_at.asc(),
    }

    order_criteria = sort_options.get(sort_by or "newest", Product.created_at.desc())

    query = query.order_by(order_criteria)

    return query.offset(skip).limit(limit).all()


def get_one(
    db: Session,
    product_id: int,
    include_inactive: bool = False,
) -> Optional[Product]:
    query = db.query(Product).filter(Product.id == product_id)
    if not include_inactive:
        query = query.filter(Product.is_active == True)
    return query.first()


def create(db: Session, product: ProductCreate, creator_id: int) -> Product:

    product_data = product.model_dump()
    if product_data.get("image_url"):
        product_data["image_url"] = str(product_data["image_url"])
    db_product = Product(**product_data)
    db_product.user_id = creator_id

    try:
        db.add(db_product)
        db.commit()
        db.refresh(db_product)
        return db_product
    except SQLAlchemyError:
        db.rollback()
        raise


def update(
    db: Session, product_id: int, product_data: ProductUpdate
) -> Optional[Product]:
    db_product = get_one(db, product_id, include_inactive=True)
    if db_product:
        update_data = product_data.model_dump(exclude_unset=True, mode="json")
        for key, value in update_data.items():
            if hasattr(db_product, key):
                setattr(db_product, key, value)
        try:
            db.add(db_product)
            db.commit()
            db.refresh(db_product)
            return db_product
        except SQLAlchemyError:
            db.rollback()
            raise
    return None


def deactivate(db: Session, product_id: int) -> Optional[Product]:
    db_product = get_one(db, product_id)
    if not db_product:
        return None
    if not db_product.is_active:
        return db_product
    try:
        db_product.is_active = False
        db.add(db_product)
        db.commit()
        db.refresh(db_product)
        return db_product
    except SQLAlchemyError:
        db.rollback()
        raise


def upload_image(db: Session, product_id: int, file: UploadFile) -> Optional[Product]:
    db_product = get_one(db, product_id, include_inactive=True)
    if not db_product:
        return None

    filename = file.filename if file.filename else f"product_{product_id}.jpg"

    upload_dir = f"static/uploads/products/{product_id}"

    os.makedirs(upload_dir, exist_ok=True)

    file_path = os.path.join(upload_dir, filename)

    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        db_product.image_url = f"/{file_path.replace(os.sep, '/')}"
        db.commit()
        db.refresh(db_product)
        return db_product
    except Exception as e:
        db.rollback()
        raise e
