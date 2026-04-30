from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from models import Product, Category, SiteConfig
from schemas import HomepageData, ProductListItem, CategoryOut
from sqlalchemy import func

router = APIRouter(prefix="/api/homepage", tags=["首页"])


def _product_to_list_item(p: Product) -> ProductListItem:
    cover = p.images[0].image_url if p.images else None
    cat_name = p.category.name if p.category else None
    return ProductListItem(
        id=p.id, sku=p.sku, name=p.name,
        price=p.price, stock=p.stock, is_active=p.is_active,
        is_hot=p.is_hot, is_banner=p.is_banner,
        category_id=p.category_id, category_name=cat_name,
        cover_image=cover,
    )


@router.get("", response_model=HomepageData)
def get_homepage(db: Session = Depends(get_db)):
    # 轮播橱窗商品
    banners = (
        db.query(Product)
        .filter(Product.is_banner == True, Product.is_active == True)
        .order_by(Product.banner_sort)
        .all()
    )

    # 热卖商品
    hot_products = (
        db.query(Product)
        .filter(Product.is_hot == True, Product.is_active == True)
        .order_by(Product.hot_sort)
        .all()
    )

    # 活跃分类
    categories = (
        db.query(Category)
        .filter(Category.is_active == True)
        .order_by(Category.sort_order, Category.id)
        .all()
    )

    cat_out = []
    for c in categories:
        count = db.query(func.count(Product.id)).filter(
            Product.category_id == c.id, Product.is_active == True
        ).scalar()
        cat_out.append(CategoryOut(
            id=c.id, name=c.name, icon=c.icon,
            sort_order=c.sort_order, is_active=c.is_active,
            product_count=count,
        ))

    return HomepageData(
        banners=[_product_to_list_item(p) for p in banners],
        hot_products=[_product_to_list_item(p) for p in hot_products],
        categories=cat_out,
    )


@router.get("/site-config")
def get_site_config(db: Session = Depends(get_db)):
    configs = db.query(SiteConfig).all()
    return {c.key: c.value for c in configs}
