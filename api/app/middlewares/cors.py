from fastapi.middleware.cors import CORSMiddleware


def setup_cors(app):
    origins = [
        "http://localhost:4200",
        "http://localhost:4201",
    ]
    app.add_middleware(
        CORSMiddleware,
        allow_origins=origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
