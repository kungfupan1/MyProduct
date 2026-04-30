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


# ── 商品 ──
class ProductImageOut(BaseModel):
    id: int
    image_url: str
    sort_order: int

    class Config:
        from_attributes = True


class ProductListItem(BaseModel):
    id: int
    sku: str
    name: str
    price: float
    stock: int
    is_active: bool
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
    images: List[ProductImageOut] = []

    class Config:
        from_attributes = True


class ProductUpdate(BaseModel):
    name: Optional[str] = None
    price: Optional[float] = None
    stock: Optional[int] = None
    description: Optional[str] = None
    is_active: Optional[bool] = None


# ── 批量上架 ──
class ImageInput(BaseModel):
    url: str
    sort_order: int = 0


class BatchProductItem(BaseModel):
    sku: str
    name: str
    price: float = 0
    stock: int = 0
    description: Optional[str] = None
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


class FavoriteOut(BaseModel):
    id: int
    product_id: int
    product: ProductListItem

    class Config:
        from_attributes = True
