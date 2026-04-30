from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional

from database import get_db
from models import Product, ProductImage, Category, User
from schemas import (
    BatchUploadRequest,
    BatchUploadResult,
    ProductUpdate,
    ProductListItem,
)
from utils.auth import require_admin

router = APIRouter(prefix="/api/admin/products", tags=["后台管理"], dependencies=[Depends(require_admin)])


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


def _get_or_create_category(db: Session, name: str) -> Optional[int]:
    """根据分类名查找或创建分类，返回 category_id"""
    if not name:
        return None
    c = db.query(Category).filter(Category.name == name).first()
    if not c:
        c = Category(name=name)
        db.add(c)
        db.flush()
    return c.id


@router.post("/batch", response_model=BatchUploadResult)
def batch_upload(req: BatchUploadRequest, db: Session = Depends(get_db)):
    result = BatchUploadResult()

    for item in req.products:
        cat_id = _get_or_create_category(db, item.category) if item.category else None
        existing = db.query(Product).filter(Product.sku == item.sku).first()

        if existing:
            existing.name = item.name
            existing.price = item.price
            existing.stock = item.stock
            if item.description is not None:
                existing.description = item.description
            if cat_id is not None:
                existing.category_id = cat_id

            db.query(ProductImage).filter(ProductImage.product_id == existing.id).delete()
            for img in item.images:
                db.add(ProductImage(product_id=existing.id, image_url=img.url, sort_order=img.sort_order))

            result.updated += 1
            result.details.append(f"更新: {item.sku}")
        else:
            product = Product(
                sku=item.sku, name=item.name,
                price=item.price, stock=item.stock,
                description=item.description, category_id=cat_id,
            )
            db.add(product)
            db.flush()

            for img in item.images:
                db.add(ProductImage(product_id=product.id, image_url=img.url, sort_order=img.sort_order))

            result.created += 1
            result.details.append(f"新建: {item.sku}")

    db.commit()
    return result


@router.get("", response_model=dict)
def list_products(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    keyword: Optional[str] = Query(None),
    db: Session = Depends(get_db),
):
    query = db.query(Product)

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

    return {
        "total": total, "page": page, "page_size": page_size,
        "items": [_to_list_item(p) for p in products],
    }


@router.put("/{product_id}")
def update_product(product_id: int, data: ProductUpdate, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="商品不存在")

    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(product, key, value)

    db.commit()
    return {"message": "更新成功"}


@router.delete("/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="商品不存在")
    db.delete(product)
    db.commit()
    return {"message": "删除成功"}
