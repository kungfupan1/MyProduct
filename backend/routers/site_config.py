from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from models import SiteConfig, User
from schemas import SiteConfigUpdate
from utils.auth import require_admin

router = APIRouter(prefix="/api/admin/site-config", tags=["网站配置"], dependencies=[Depends(require_admin)])


@router.get("")
def get_all_config(db: Session = Depends(get_db)):
    configs = db.query(SiteConfig).all()
    return [{"key": c.key, "value": c.value, "comment": c.comment} for c in configs]


@router.put("")
def update_config(data: SiteConfigUpdate, db: Session = Depends(get_db)):
    for item in data.items:
        existing = db.query(SiteConfig).filter(SiteConfig.key == item.key).first()
        if existing:
            existing.value = item.value
            if item.comment is not None:
                existing.comment = item.comment
        else:
            db.add(SiteConfig(key=item.key, value=item.value, comment=item.comment))
    db.commit()
    return {"message": "保存成功"}
