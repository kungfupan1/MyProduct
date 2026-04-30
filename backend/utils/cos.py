from qcloud_cos import CosConfig, CosS3Client

from config import settings


def get_cos_client() -> CosS3Client:
    config = CosConfig(
        Region=settings.COS_REGION,
        SecretId=settings.COS_SECRET_ID,
        SecretKey=settings.COS_SECRET_KEY,
    )
    return CosS3Client(config)


def generate_object_key(sku: str, filename: str) -> str:
    """生成 COS 对象存储路径: pallet/{sku}/{filename}"""
    import uuid
    ext = filename.rsplit(".", 1)[-1] if "." in filename else ""
    unique_name = f"{uuid.uuid4().hex[:8]}_{filename}" if filename else f"{uuid.uuid4().hex}.{ext}"
    return f"pallet/{sku}/{unique_name}"


def get_cos_base_url() -> str:
    """获取 COS 基础访问 URL"""
    return f"https://{settings.COS_BUCKET}.cos.{settings.COS_REGION}.myqcloud.com"


def upload_bytes(key: str, data: bytes, content_type: str = "image/jpeg") -> str:
    """上传二进制数据到 COS，返回完整访问 URL"""
    client = get_cos_client()
    client.put_object(
        Bucket=settings.COS_BUCKET,
        Key=key,
        Body=data,
        ContentType=content_type,
    )
    return f"{get_cos_base_url()}/{key}"
