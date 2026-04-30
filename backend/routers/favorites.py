from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from database import get_db
from models import Favorite, Product, ProductImage, User
from schemas import FavoriteToggle, FavoriteOut, ProductListItem
from utils.auth import get_current_user

router = APIRouter(prefix="/api/favorites", tags=["收藏夹"], dependencies=[Depends(get_current_user)])


@router.post("")
def toggle_favorite(req: FavoriteToggle, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    existing = (
        db.query(Favorite)
        .filter(Favorite.user_id == current_user.id, Favorite.product_id == req.product_id)
        .first()
    )

    if existing:
        db.delete(existing)
        db.commit()
        return {"message": "已取消收藏", "favorited": False}
    else:
        # 确认商品存在
        if not db.query(Product).filter(Product.id == req.product_id).first():
            raise HTTPException(status_code=404, detail="商品不存在")
        fav = Favorite(user_id=current_user.id, product_id=req.product_id)
        db.add(fav)
        db.commit()
        return {"message": "已收藏", "favorited": True}


@router.get("")
def list_favorites(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    query = db.query(Favorite).filter(Favorite.user_id == current_user.id)

    total = query.count()
    favorites = (
        query.order_by(Favorite.created_at.desc())
        .offset((page - 1) * page_size)
        .limit(page_size)
        .all()
    )

    items = []
    for fav in favorites:
        p = fav.product
        cover = None
        if p.images:
            cover = p.images[0].image_url
        items.append({
            "id": fav.id,
            "product_id": p.id,
            "product": {
                "id": p.id,
                "sku": p.sku,
                "name": p.name,
                "price": p.price,
                "stock": p.stock,
                "is_active": p.is_active,
                "cover_image": cover,
            },
        })

    return {"total": total, "page": page, "page_size": page_size, "items": items}
