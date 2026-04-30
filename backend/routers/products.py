from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session, joinedload

from database import get_db
from models import Product, ProductImage
from schemas import ProductListItem, ProductDetail

router = APIRouter(prefix="/api/products", tags=["商品展示"])


def _to_list_item(p: Product) -> ProductListItem:
    cover = p.images[0].image_url if p.images else None
    cat_name = p.category.name if p.category else None
    return ProductListItem(
        id=p.id, sku=p.sku, name=p.name,
        price=p.price, stock=p.stock, is_active=p.is_active,
        is_hot=p.is_hot, is_banner=p.is_banner,
        category_id=p.category_id, category_name=cat_name,
        cover_image=cover,
    )


@router.get("", response_model=dict)
def list_products(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    keyword: Optional[str] = Query(None),
    category_id: Optional[int] = Query(None),
    db: Session = Depends(get_db),
):
    query = db.query(Product).filter(Product.is_active == True)

    if keyword:
        query = query.filter(
            (Product.name.contains(keyword)) | (Product.sku.contains(keyword))
        )
    if category_id is not None:
        query = query.filter(Product.category_id == category_id)

    total = query.count()
    products = (
        query.order_by(Product.created_at.desc())
        .offset((page - 1) * page_size)
        .limit(page_size)
        .all()
    )

    return {
        "total": total,
        "page": page,
        "page_size": page_size,
        "items": [_to_list_item(p) for p in products],
    }


@router.get("/{sku}", response_model=ProductDetail)
def get_product(sku: str, db: Session = Depends(get_db)):
    product = (
        db.query(Product)
        .options(joinedload(Product.images), joinedload(Product.category))
        .filter(Product.sku == sku)
        .first()
    )
    if not product:
        raise HTTPException(status_code=404, detail="商品不存在")
    cat_name = product.category.name if product.category else None
    return ProductDetail(
        id=product.id, sku=product.sku, name=product.name,
        price=product.price, stock=product.stock,
        description=product.description, is_active=product.is_active,
        is_hot=product.is_hot, is_banner=product.is_banner,
        category_id=product.category_id, category_name=cat_name,
        images=product.images,
    )
