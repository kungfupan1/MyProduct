# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

货盘网站 — product showcase platform with admin-managed homepage sections.

- **V1.0**: Admin bulk-uploads products (Excel + SKU-named image folders → COS). Homepage shows banner carousel, hot selling section, and category-based browsing. Users can login, browse, and favorite.
- **V2.0 (planned)**: WeChat/Alipay payment. `Order` model is pre-designed.

## Tech Stack

- **Backend**: Python + FastAPI + SQLAlchemy ORM + SQLite (configurable to MySQL/PostgreSQL)
- **User Frontend** (`user-web/`): Vue 3 + Tailwind CSS — dark theme, glassmorphism UI
- **Admin Panel** (`admin-web/`): Vue 3 + Tailwind CSS — separate app on port 5174
- **Storage**: Tencent Cloud COS
- **Deployment**: Docker Compose + Nginx

## Project Structure

```
backend/           # FastAPI API server (port 8000)
  routers/         # auth, products, admin_products, favorites, upload, categories, homepage, site_config
  utils/           # auth (JWT), cos (Tencent COS SDK)
user-web/          # User-facing showcase site (port 5173 dev / 80 prod)
admin-web/         # Admin management panel (port 5174 dev / 8080 prod)
.env               # ALL config: COS keys, JWT secret, DB URL, admin credentials
```

## Key Architecture

### Homepage Sections (controlled by admin)
1. **Banner carousel** — products with `is_banner=True`, sorted by `banner_sort`
2. **Hot selling** — products with `is_hot=True`, sorted by `hot_sort`
3. **Categories** — `categories` table, each product has `category_id`

### Database Tables
- `users` — `is_admin` flag distinguishes role. `wechat_openid` for V2.
- `categories` — name, icon, sort_order, is_active
- `products` — sku (unique), is_active, is_hot, is_banner, banner_sort, hot_sort, category_id
- `product_images` — 1:N, `sort_order` from filename ordering, stores COS URLs
- `favorites` — user ↔ product
- `site_config` — key-value store for contact info, footer text, etc.
- `orders` (V2) — with `transaction_id` for WeChat Pay

### Batch Upload Flow
1. Admin selects Excel (columns: SKU/名称/价格/库存/描述/分类) + image folder
2. `admin-web` parses Excel, groups images by SKU subfolder name
3. Images uploaded to COS via `/api/upload`, URLs collected
4. Combined JSON sent to `POST /api/admin/products/batch` → upsert

## Development Commands

```bash
# Backend
cd backend
pip install -r requirements.txt
python init_db.py                  # creates tables + default admin + site config
uvicorn main:app --reload --port 8000

# User frontend
cd user-web
npm install
npm run dev                        # http://localhost:5173

# Admin panel
cd admin-web
npm install
npm run dev                        # http://localhost:5174
```

Docker: `docker-compose up -d --build` (user-web :80, admin-web :8080, backend :8000)

## Config

All config in `.env` at project root. Never hardcoded. See `.env.example` for template.
