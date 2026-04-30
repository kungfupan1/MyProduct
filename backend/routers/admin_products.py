from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from database import get_db
from models import Product, ProductImage, User
from schemas import (
    BatchUploadRequest,
    BatchUploadResult,
    ProductDetail,
    ProductUpdate,
    ProductListItem,
)
from utils.auth import require_admin

router = APIRouter(prefix="/api/admin/products", tags=["后台管理"], dependencies=[Depends(require_admin)])


@router.post("/batch", response_model=BatchUploadResult)
def batch_upload(req: BatchUploadRequest, db: Session = Depends(get_db)):
    result = BatchUploadResult()

    for item in req.products:
        existing = db.query(Product).filter(Product.sku == item.sku).first()

        if existing:
            # 更新已有商品
            existing.name = item.name
            existing.price = item.price
            existing.stock = item.stock
            if item.description is not None:
                existing.description = item.description

            # 删除旧图片，写入新图片
            db.query(ProductImage).filter(ProductImage.product_id == existing.id).delete()
            for img in item.images:
                db.add(ProductImage(product_id=existing.id, image_url=img.url, sort_order=img.sort_order))

            result.updated += 1
            result.details.append(f"更新: {item.sku}")
        else:
            # 新建商品
            product = Product(
                sku=item.sku,
                name=item.name,
                price=item.price,
                stock=item.stock,
                description=item.description,
            )
            db.add(product)
            db.flush()  # 获取 product.id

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
    keyword: str = Query(None),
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
