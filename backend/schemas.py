from typing import Optional, List
from pydantic import BaseModel


# ── 认证 ──
class LoginRequest(BaseModel):
    username: str
    password: str


class RegisterRequest(BaseModel):
    username: str
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    is_admin: bool = False


# ── 分类 ──
class CategoryCreate(BaseModel):
    name: str
    icon: Optional[str] = None
    sort_order: int = 0


class CategoryOut(BaseModel):
    id: int
    name: str
    icon: Optional[str] = None
    sort_order: int
    is_active: bool
    product_count: int = 0

    class Config:
        from_attributes = True


# ── 商品图片 ──
class ProductImageOut(BaseModel):
    id: int
    image_url: str
    sort_order: int

    class Config:
        from_attributes = True


class ImageInput(BaseModel):
    url: str
    sort_order: int = 0


# ── 商品 ──
class ProductListItem(BaseModel):
    id: int
    sku: str
    name: str
    price: float
    stock: int
    is_active: bool
    is_hot: bool = False
    is_banner: bool = False
    category_id: Optional[int] = None
    category_name: Optional[str] = None
    cover_image: Optional[str] = None

    class Config:
        from_attributes = True


class ProductDetail(BaseModel):
    id: int
    sku: str
    name: str
    price: float
    stock: int
    description: Optional[str] = None
    is_active: bool
    is_hot: bool = False
    is_banner: bool = False
    category_id: Optional[int] = None
    category_name: Optional[str] = None
    images: List[ProductImageOut] = []

    class Config:
        from_attributes = True


class ProductUpdate(BaseModel):
    name: Optional[str] = None
    price: Optional[float] = None
    stock: Optional[int] = None
    description: Optional[str] = None
    is_active: Optional[bool] = None
    is_hot: Optional[bool] = None
    is_banner: Optional[bool] = None
    banner_sort: Optional[int] = None
    hot_sort: Optional[int] = None
    category_id: Optional[int] = None


# ── 批量上架 ──
class BatchProductItem(BaseModel):
    sku: str
    name: str
    price: float = 0
    stock: int = 0
    description: Optional[str] = None
    category: Optional[str] = None
    images: List[ImageInput] = []


class BatchUploadRequest(BaseModel):
    products: List[BatchProductItem]


class BatchUploadResult(BaseModel):
    created: int = 0
    updated: int = 0
    skipped: int = 0
    details: List[str] = []


# ── 收藏 ──
class FavoriteToggle(BaseModel):
    product_id: int


# ── 首页数据 ──
class HomepageData(BaseModel):
    banners: List[ProductListItem] = []
    hot_products: List[ProductListItem] = []
    categories: List[CategoryOut] = []


# ── 网站配置 ──
class SiteConfigItem(BaseModel):
    key: str
    value: Optional[str] = None
    comment: Optional[str] = None


class SiteConfigUpdate(BaseModel):
    items: List[SiteConfigItem]
