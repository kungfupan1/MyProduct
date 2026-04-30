from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from config import settings
from database import engine, Base
from routers import auth, products, admin_products, favorites, upload, categories, homepage, site_config

# 创建所有数据库表
Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.APP_NAME, docs_url="/docs", redoc_url="/redoc")

# CORS — 允许前后端两个源
app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.FRONTEND_URL, settings.ADMIN_URL],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(auth.router)
app.include_router(products.router)
app.include_router(admin_products.router)
app.include_router(favorites.router)
app.include_router(upload.router)
app.include_router(categories.router)
app.include_router(homepage.router)
app.include_router(site_config.router)


@app.get("/")
def root():
    return {"app": settings.APP_NAME, "env": settings.APP_ENV}


@app.get("/health")
def health():
    return {"status": "ok"}
