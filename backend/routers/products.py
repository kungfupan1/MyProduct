from typing import Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session, joinedload

from database import get_db
from models import Product, ProductImage
from schemas import ProductListItem, ProductDetail

router = APIRouter(prefix="/api/products", tags=["商品展示"])


@router.get("", response_model=dict)
def list_products(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    keyword: Optional[str] = Query(None, description="按名称或 SKU 搜索"),
    db: Session = Depends(get_db),
):
    query = db.query(Product).filter(Product.is_active == True)

    if keyword:
        query = query.filter(
            (Product.name.contains(keyword)) | (Product.sku.contains(keyword))
        )

    total = query.count()
    products = (
        query.order_by(Product.created_at.desc())
        .offset((page - 1) * page_size)
        .limit(page_size)
        .all()
    )

    items = []
    for p in products:
        cover = None
        if p.images:
            cover = p.images[0].image_url
        items.append(
            ProductListItem(
                id=p.id,
                sku=p.sku,
                name=p.name,
                price=p.price,
                stock=p.stock,
                is_active=p.is_active,
                cover_image=cover,
            )
        )

    return {"total": total, "page": page, "page_size": page_size, "items": items}


@router.get("/{sku}", response_model=ProductDetail)
def get_product(sku: str, db: Session = Depends(get_db)):
    product = (
        db.query(Product)
        .options(joinedload(Product.images))
        .filter(Product.sku == sku)
        .first()
    )
    if not product:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="商品不存在")
    return product
