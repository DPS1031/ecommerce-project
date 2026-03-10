from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.openapi.utils import get_openapi

# from config import settings
# from fastapi import APIRouter
from app.routes import auth_routes, admin_routes, product_routes
from app.middlewares.cors import setup_cors
from app.middlewares.compression import setup_compression
import os

app = FastAPI(
    title="Ecommerce API",
    description="""
    REST API for e-commerce system.

    ## Public Endpoints
    - **GET /api/v1/products** - List products
    - **GET /api/v1/products/{id}** - Get product

    ## Admin Endpoints (Require authentication)
    - **POST /api/v1/auth/login** - Log in
    - **POST /api/v1/admin/products** - Create product
    - **PUT /api/v1/admin/products/{id}** - Update product
    - **DELETE /api/v1/admin/products/{id}** - Delete product
    """,
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
)

base_path = os.path.dirname(os.path.abspath(__file__))
static_path = os.path.join(base_path, "..", "static")

if not os.path.exists(static_path):
    os.makedirs(static_path)

setup_cors(app)
setup_compression(app)

app.include_router(auth_routes.router)
app.include_router(admin_routes.router)
app.include_router(product_routes.router)
app.mount("/static", StaticFiles(directory=static_path), name="static")


@app.get("/", tags=["Root"], include_in_schema=False)
async def read_root():
    return {
        "message": "Welcome to Ecommerce API",
        "docs": "/docs",
        "version": app.version,
    }


def custom_openapi():

    if app.openapi_schema:
        return app.openapi_schema

    openapi_schema = get_openapi(
        title=app.title,
        version=app.version,
        description="API REST for ecommerce system",
        routes=app.routes,
    )

    # Configurar seguridad JWT para endpoints admin

    if "components" not in openapi_schema:
        openapi_schema["components"] = {}

    openapi_schema["components"]["securitySchemes"] = {
        "cookieAuth": {
            "type": "apiKey",
            "in": "cookie",
            "name": "auth_token",
            "description": "Token JWT stored in HttpOnly cookie",
        }
    }

    app.openapi_schema = openapi_schema
    return app.openapi_schema


app.openapi = custom_openapi
