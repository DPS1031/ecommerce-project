# 🛒 Omni-Commerce: Full-Stack E-Commerce Platform

[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com/)
[![Angular](https://img.shields.io/badge/Angular-DD0031?style=for-the-badge&logo=angular)](https://angular.io/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql)](https://www.postgresql.org/)
[![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker)](https://www.docker.com/)
[![TailwindCSS](https://img.shields.io/badge/Tailwind_CSS-38B2AC?style=for-the-badge&logo=tailwind-css&logoColor=white)](https://tailwindcss.com/)
[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)

A production-ready, full-stack e-commerce platform built from a **Figma prototype**, featuring a FastAPI backend with JWT authentication, two decoupled Angular applications, PostgreSQL with versioned migrations, and full Docker orchestration.

> 👤 **Author:** [David Pedroza Sánchez](https://www.linkedin.com/in/david-pedroza-sanchez-9525b0346)

---

## 📸 Screenshots

### 🛍️ Public Storefront — Product Catalog with Filters
<img width="1316" height="904" alt="image" src="https://github.com/user-attachments/assets/47b65859-93bf-42e5-888e-8ec8ca780e12" />


### 🔐 Admin Panel — Login
<img width="1316" height="907" alt="image" src="https://github.com/user-attachments/assets/1b91eb25-6d9c-4b07-934e-4c85d8ac3f14" />


### 📊 Admin Panel — Product Management Dashboard
<img width="1286" height="917" alt="image" src="https://github.com/user-attachments/assets/663c6f1d-acd5-4a2a-9d43-5d81403dcdee" />


---

## ✨ Features

### 🛍️ Public Storefront (Client)
- Product catalog fetched live from the database
- Real-time search with debounce (300ms) to minimize API calls
- Filter by category and price range (client-side computed signals)
- Responsive grid layout with product cards
- Lazy-loaded routes for optimized performance

### 🔐 Admin Dashboard
- Secure login with JWT stored in **HttpOnly cookies** (XSS-proof)
- Full product CRUD — Create, Read, Update, soft-Delete
- Reactivate deactivated products directly from the edit form
- Inventory stats dashboard: total products, inventory value, category count (all computed dynamically from live data)
- Product search with debounce hitting the backend database
- Visual distinction for inactive products (grayscale + opacity)
- Backend-powered search across the full product catalog

### 🔧 Backend API
- RESTful API with **MVC architecture** (Models, Schemas, Controllers, Routes)
- Public endpoints — no authentication required for the storefront
- Protected admin endpoints — JWT cookie validation on every request
- Automatic Swagger UI (`/docs`) and ReDoc (`/redoc`) documentation
- GZIP compression middleware
- CORS configured for multi-origin frontend support
- SQLAlchemy connection pooling (QueuePool)
- Soft delete pattern — products are deactivated, not destroyed

### 🗄️ Database
- PostgreSQL with **Flyway versioned migrations** (V1–V5)
- Trigger-based `updated_at` auto-updates on every table
- Indexed columns for optimized queries (name, category, is_active, created_at)
- Seeded admin user and sample products included

---

## 🚀 Tech Stack

| Layer | Technology | Version |
|-------|-----------|---------|
| Backend | FastAPI | 0.128.0 |
| Language | Python | 3.12 |
| ORM | SQLAlchemy | 2.0 |
| Validation | Pydantic V2 | 2.x |
| Authentication | PyJWT + HttpOnly Cookies | — |
| Database | PostgreSQL | 18 |
| Migrations | Flyway | 12.x |
| Frontend | Angular Standalone | 18+ |
| Styling | Tailwind CSS | 3.x |
| Containerization | Docker & Docker Compose | — |
| Web Server | Nginx (Alpine) | — |

---

## 🏗️ Architecture

```
┌─────────────────┐     ┌─────────────────┐
│   UI Client     │     │   UI Admin      │
│  Angular :4200  │     │  Angular :4201  │
└────────┬────────┘     └────────┬────────┘
         │                       │
         │    ┌─────────────┐    │
         └────►  FastAPI    ◄────┘
              │   :8000     │
              └──────┬──────┘
                     │
              ┌──────▼──────┐
              │  PostgreSQL │
              │    :5432    │
              └──────▲──────┘
                     │
              ┌──────┴──────┐
              │   Flyway    │
              │ (migrations)│
              └─────────────┘
```

### Security Model

| Endpoint Type | Authentication | Used By |
|--------------|----------------|---------|
| `GET /api/v1/products/*` | None — Public | Storefront, Swagger |
| `POST /api/v1/auth/login` | Credentials | Admin login form |
| `/api/v1/admin/*` | JWT HttpOnly Cookie | Admin dashboard |

---

## 📂 Project Structure

```
omni-commerce/
├── api/                    # FastAPI backend
│   ├── app/
│   │   ├── controllers/    # Business logic
│   │   ├── models/         # SQLAlchemy ORM models
│   │   ├── routes/         # Endpoint definitions
│   │   ├── schemas/        # Pydantic request/response schemas
│   │   ├── security/       # JWT handler & password hashing
│   │   ├── middlewares/    # CORS & compression
│   │   ├── database/       # Connection pool & session
│   │   ├── config.py       # Environment settings
│   │   └── main.py         # App entry point
│   ├── Dockerfile
│   └── requirements.txt
│
├── db/
│   ├── migrations/         # Flyway SQL migrations (V1–V5)
│   └── Docker-compose.db.yml
│
├── ui/
│   ├── admin/              # Angular admin dashboard (:4201)
│   │   └── src/app/
│   │       ├── Core/       # Services, Models, Interceptors
│   │       ├── Features/   # ProductFormCreate, ProductFormUpdate
│   │       └── Layout/     # Auth, Header, Home, Footer
│   ├── client/             # Angular public storefront (:4200)
│   │   └── src/app/
│   │       ├── Core/       # Services, Models
│   │       ├── Features/   # ProductList, ProductDetail
│   │       └── Layout/     # Header, Home, Footer
│   ├── Dockerfile          # Multi-stage build (Node → Nginx)
│   └── nginx.conf
│
├── docker-compose.yml      # Full orchestration
├── .env.example            # Environment variable template
└── README.md
```

---

## 🛠️ Local Setup

### Prerequisites

- [Docker Desktop](https://www.docker.com/products/docker-desktop/) with Docker Compose
- [Node.js 20+](https://nodejs.org/) & npm (for local frontend dev)
- [Python 3.12+](https://www.python.org/) (for local API dev)

---

### ⚡ Quick Start — Full Docker (Recommended)

This spins up the entire stack with a single command.

**1. Clone the repository**
```bash
git clone https://github.com/your-username/omni-commerce.git
cd omni-commerce
```

**2. Configure environment variables**
```bash
cp .env.example .env
# Edit .env with your values (defaults work for local development)
```

**3. Launch everything**
```bash
docker-compose up --build
```

Docker Compose will start services in the correct order:
1. **PostgreSQL** — waits until healthy
2. **Flyway** — runs all migrations automatically
3. **FastAPI** — starts after migrations complete
4. **Angular Client & Admin** — built and served via Nginx

| Service | URL |
|---------|-----|
| 🛍️ Storefront | http://localhost:4200 |
| 🔐 Admin Panel | http://localhost:4201 |
| 📡 API Docs (Swagger) | http://localhost:8000/docs |
| 📘 API Docs (ReDoc) | http://localhost:8000/redoc |

---

### 🔧 Local Development (Without Docker)

#### Database only
```bash
cd db
docker-compose -f Docker-compose.db.yml up -d
docker-compose -f Docker-compose.db.yml --profile migrate up flyway
```

#### Backend
```bash
cd api
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\Activate.ps1
pip install -r requirements.txt
cp .env.example .env            # Edit DATABASE_URL to use localhost:5432
uvicorn app.main:app --reload
```

#### Frontend — Admin
```bash
cd ui/admin
npm install
npm start                       # Runs on http://localhost:4201
```

#### Frontend — Client
```bash
cd ui/client
npm install
npm start                       # Runs on http://localhost:4200
```

---

## 🔑 Default Credentials

| Field | Value |
|-------|-------|
| Email | `admin@ecommerce.com` |
| Password | `admin123` |
| Role | `admin` |

> ⚠️ Change these credentials before deploying to any public environment.

---

## 🔐 Security Highlights

- **HttpOnly JWT Cookies** — tokens are inaccessible to JavaScript, protecting against XSS attacks
- **bcrypt password hashing** — industry-standard one-way hashing via passlib
- **Role-based access control** — `admin` and `superadmin` roles enforced at the API level
- **CORS** — restricted to known frontend origins
- **Soft delete** — products are deactivated, never permanently destroyed, preserving data integrity
- **Environment variables** — all secrets loaded from `.env`, never hardcoded

---

## 📡 API Reference

### Public Endpoints (No authentication)

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/v1/products` | List all active products |
| `GET` | `/api/v1/products/{id}` | Get a single product |
| `GET` | `/docs` | Swagger UI |
| `GET` | `/redoc` | ReDoc |

### Auth Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/v1/auth/login` | Admin login — sets JWT cookie |
| `POST` | `/api/v1/auth/logout` | Clears JWT cookie |
| `GET` | `/api/v1/auth/me` | Get current authenticated user |

### Admin Endpoints (JWT Cookie required)

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/v1/admin/products` | List all products (including inactive) |
| `GET` | `/api/v1/admin/products/{id}` | Get product by ID |
| `POST` | `/api/v1/admin/products` | Create new product |
| `PUT` | `/api/v1/admin/products/{id}` | Update product |
| `DELETE` | `/api/v1/admin/products/{id}` | Deactivate product (soft delete) |
| `POST` | `/api/v1/admin/products/{id}/image` | Upload product image |

---

## 🗄️ Database Migrations (Flyway)

| Version | Description |
|---------|-------------|
| V1 | Create `users` table with role constraints and `updated_at` trigger |
| V2 | Create `products` table with price/stock constraints and `updated_at` trigger |
| V3 | Add indexes on `name`, `category`, `is_active`, `created_at` |
| V4 | Seed default admin user |
| V5 | Seed sample product catalog |

> ⚠️ Flyway migrations are **immutable** once applied. To add new schema changes, always create a new migration file (V6, V7, etc.).

---

## 🤝 Contributing

Contributions, issues and feature requests are welcome. Feel free to open a [GitHub Issue](../../issues) or submit a pull request.

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

<p align="center">
  Built with ❤️ by <a href="https://www.linkedin.com/in/david-pedroza-sanchez-9525b0346">David Pedroza Sánchez</a>
</p>
