from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import func

from database import get_db
from models import Category, Product, User
from schemas import CategoryCreate, CategoryOut
from utils.auth import require_admin

router = APIRouter(prefix="/api/categories", tags=["分类"])


@router.get("", response_model=list[CategoryOut])
def list_categories(
    active_only: bool = Query(False),
    db: Session = Depends(get_db),
):
    query = db.query(Category)
    if active_only:
        query = query.filter(Category.is_active == True)
    categories = query.order_by(Category.sort_order, Category.id).all()

    result = []
    for c in categories:
        count = db.query(func.count(Product.id)).filter(
            Product.category_id == c.id, Product.is_active == True
        ).scalar()
        result.append(CategoryOut(
            id=c.id, name=c.name, icon=c.icon,
            sort_order=c.sort_order, is_active=c.is_active,
            product_count=count,
        ))
    return result


@router.post("", response_model=CategoryOut)
def create_category(data: CategoryCreate, db: Session = Depends(get_db), _: User = Depends(require_admin)):
    existing = db.query(Category).filter(Category.name == data.name).first()
    if existing:
        raise HTTPException(status_code=400, detail="分类名已存在")
    c = Category(name=data.name, icon=data.icon, sort_order=data.sort_order)
    db.add(c)
    db.commit()
    db.refresh(c)
    return CategoryOut(id=c.id, name=c.name, icon=c.icon, sort_order=c.sort_order, is_active=c.is_active, product_count=0)


@router.put("/{category_id}")
def update_category(category_id: int, data: CategoryCreate, db: Session = Depends(get_db), _: User = Depends(require_admin)):
    c = db.query(Category).filter(Category.id == category_id).first()
    if not c:
        raise HTTPException(status_code=404, detail="分类不存在")
    c.name = data.name
    if data.icon is not None:
        c.icon = data.icon
    c.sort_order = data.sort_order
    db.commit()
    return {"message": "更新成功"}


@router.delete("/{category_id}")
def delete_category(category_id: int, db: Session = Depends(get_db), _: User = Depends(require_admin)):
    c = db.query(Category).filter(Category.id == category_id).first()
    if not c:
        raise HTTPException(status_code=404, detail="分类不存在")
    # 把该分类下的商品 category_id 置空
    db.query(Product).filter(Product.category_id == category_id).update({"category_id": None})
    db.delete(c)
    db.commit()
    return {"message": "删除成功"}
