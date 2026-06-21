from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, SessionLocal, engine
from app.models import Categoria, Pedido, Producto
from app.routes import categorias, pedidos, productos
from app.seed import cargar_datos_iniciales


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        cargar_datos_iniciales(db)
    finally:
        db.close()
    yield


app = FastAPI(
    title="API App Estudio Fotográfico",
    description="Backend inicial para venta de productos y servicios de un estudio fotográfico.",
    version="1.0.0",
    lifespan=lifespan,
)


origenes_permitidos = [
    "http://localhost:4200",
    "http://127.0.0.1:4200",
    "http://localhost",
    "http://127.0.0.1",
    "http://10.0.2.2",
    "http://10.0.2.2:8000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origenes_permitidos,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(categorias.router)
app.include_router(productos.router)
app.include_router(pedidos.router)


@app.get("/")
def health_check():
    return {"message": "API de App Estudio Fotográfico funcionando correctamente"}
