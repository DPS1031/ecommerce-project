# 🛒 Omni-Commerce: Full-Stack E-Commerce Solution

[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com/)
[![Angular](https://img.shields.io/badge/Angular-DD0031?style=for-the-badge&logo=angular)](https://angular.io/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql)](https://www.postgresql.org/)
[![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker)](https://www.docker.com/)

A comprehensive, production-ready e-commerce platform featuring a robust **FastAPI** backend, a high-performance **Angular** frontend, and automated database migrations.

---

## 🚀 Tech Stack

### Backend Ecosystem
* **Core:** [FastAPI](https://fastapi.tiangolo.com/) (Python 3.12)
* **Database & ORM:** PostgreSQL & [SQLAlchemy](https://www.sqlalchemy.org/)
* **Security:** JWT Authentication with Secure HttpOnly Cookies
* **Validation:** Pydantic V2

### Frontend & UI
* **Framework:** [Angular](https://angular.io/) & [Tailwind CSS](https://tailwindcss.com/)
* **Architecture:** Decoupled Client Interface and Admin Dashboard

### Infrastructure
* **Containerization:** Docker & Docker Compose
* **Migrations:** Flyway (Database versioning)

---

## 📂 Project Structure

ECOMMERCE-PROJECT/
├── api/            # FastAPI Source Code (Controllers, Models, Routes)
├── db/             # Database config, Flyway scripts & SQL Migrations
├── ui/             # Frontend applications
│   ├── admin/      # Admin Management Portal
│   └── client/     # Public Storefront
└── static/         # Local asset storage (Products, Uploads)

🛠️ Local Setup & Installation
📋 Prerequisites
Docker & Docker Compose

Python 3.12+

Node.js & npm

1️⃣ Clone & Environment
Bash
git clone <YOUR_REPO_URL>
cd ECOMMERCE-PROJECT

# Set up environment variables
cp api/.env.example api/.env
cp ui/client/.env.example ui/client/.env
2️⃣ Database Initialization
Spins up the PostgreSQL instance and runs Flyway migrations automatically.

Bash
cd db
docker-compose -f docker-compose.db.yml up -d
3️⃣ Backend Launch
Bash
cd api
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Start Development Server
uvicorn app.main:app --reload
📡 Interactive API Docs: http://localhost:8000/docs

4️⃣ Frontend Launch
Bash
cd ui/client
npm install
npm start
🔐 Security & Access Control
The system implements a role-based access control (RBAC) mechanism:

Roles: Admin, SuperAdmin, and User

Mechanism: Admin routes are strictly protected via auth_token JWT cookies

# 📝 Development Notes
Product Media: Images are stored locally in api/static/uploads/products/.

Git Hygiene: Do not commit static/uploads/ content or .env files to the repository.


Developed with a focus on scalability and high-fidelity performance.
