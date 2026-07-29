from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from producto.producto_router import router as producto_router

app = FastAPI()

app.include_router(producto_router)

origins = [
    "http://127.0.0.1:5500",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_methods=["*"],
    allow_headers=["*"],
)