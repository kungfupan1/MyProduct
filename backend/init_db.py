"""初始化数据库：建表 + 创建默认管理员 + 默认网站配置"""
from database import engine, SessionLocal, Base
from models import User, SiteConfig
from utils.auth import hash_password
from config import settings


DEFAULT_SITE_CONFIG = {
    "site_name": "货盘网站",
    "contact_phone": "138-0000-0000",
    "contact_wechat": "请填写微信号",
    "contact_email": "info@example.com",
    "contact_address": "请填写公司地址",
    "footer_copyright": "© 2025 货盘网站 版权所有",
    "footer_icp": "",
}


def init():
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    try:
        # 默认管理员
        admin = db.query(User).filter(User.username == settings.ADMIN_USERNAME).first()
        if not admin:
            admin = User(
                username=settings.ADMIN_USERNAME,
                password_hash=hash_password(settings.ADMIN_PASSWORD),
                is_admin=True,
            )
            db.add(admin)
            print(f"管理员账号已创建: {settings.ADMIN_USERNAME}")
        else:
            print("管理员账号已存在，跳过")

        # 默认网站配置
        for key, default_value in DEFAULT_SITE_CONFIG.items():
            if not db.query(SiteConfig).filter(SiteConfig.key == key).first():
                db.add(SiteConfig(key=key, value=default_value, comment=key))
        db.commit()
        print("网站配置已初始化")

    finally:
        db.close()


if __name__ == "__main__":
    init()
