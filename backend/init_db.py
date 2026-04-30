"""初始化数据库：建表 + 创建默认管理员账号"""
from database import engine, SessionLocal, Base
from models import User
from utils.auth import hash_password
from config import settings


def init():
    # 建表
    Base.metadata.create_all(bind=engine)

    # 创建默认管理员
    db = SessionLocal()
    try:
        admin = db.query(User).filter(User.username == settings.ADMIN_USERNAME).first()
        if not admin:
            admin = User(
                username=settings.ADMIN_USERNAME,
                password_hash=hash_password(settings.ADMIN_PASSWORD),
                is_admin=True,
            )
            db.add(admin)
            db.commit()
            print(f"管理员账号已创建: {settings.ADMIN_USERNAME}")
        else:
            print("管理员账号已存在，跳过")
    finally:
        db.close()


if __name__ == "__main__":
    init()
