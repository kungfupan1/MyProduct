# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

货盘网站 (Pallet Website) — a product showcase and management platform for bulk listing goods via Excel + folder-based image upload. The system is designed in two phases:

- **V1.0**: Admin bulk-uploads products (Excel + images in SKU-named subfolders → direct OSS upload). Users browse, search, login, and favorite products.
- **V2.0 (planned)**: WeChat/Alipay payment integration with order management. Database schema is pre-designed to support this without restructuring.

## Tech Stack

- **Frontend**: Vue 3 + Tailwind CSS
- **Backend**: Python + FastAPI + SQLAlchemy ORM
- **Database**: MySQL or PostgreSQL
- **Storage**: Cloud OSS + CDN for images
- **Deployment**: Docker + Nginx reverse proxy

## Architecture

### Core Upload Flow (most complex part)

1. Admin selects Excel file + root folder containing SKU-named subfolders with images
2. Frontend parses Excel and enumerates images per SKU
3. Frontend uploads images directly to OSS in parallel, collects URLs
4. Frontend sends combined JSON (Excel data + OSS URLs) to `POST /api/admin/products/batch`
5. Backend does bulk insert/update in database

### Database Tables

Key tables and their relationships:
- `users` — shared table for admins and regular users (distinguished by `is_admin` flag). Pre-has `wechat_openid` column for V2.
- `products` — keyed by unique `sku`. `is_active` controls listing visibility.
- `product_images` — 1:N with products. `sort_order` (from filename ordering) determines display sequence. Stores OSS URLs.
- `favorites` — user ↔ product with timestamp.
- `orders` (V2) — pre-designed with `transaction_id` for WeChat Pay integration.

### API Routes

- `/api/auth/*` — login, register (JWT-based)
- `/api/admin/products/*` — batch create, list, update, delete (admin auth required)
- `/api/products` — public product listing (first image as cover)
- `/api/products/{sku}` — product detail with all images
- `/api/favorites/*` — add/remove/list (user auth required)
- `/api/orders/*` (V2) — order creation, WeChat Pay callback

## Development Status

This project is in **design phase**. No code has been written yet. The full system design is documented in `货盘网站系统设计文档.md`.

## Development Commands (once code is scaffolded)

```bash
# Backend
cd backend
pip install -r requirements.txt
python init_db.py
uvicorn main:app --reload --port 8000

# Frontend
cd frontend
npm install
npm run dev
```
