from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session, joinedload

from app.database import get_db
from app.models.categoria import Categoria
from app.models.producto import Producto
from app.schemas.producto_schema import (
    ProductoCreate,
    ProductoResponse,
    ProductoUpdate,
)


router = APIRouter(prefix="/api/productos", tags=["Productos"])


def obtener_producto_o_404(
    db: Session,
    producto_id: int,
    incluir_inactivos: bool = True,
) -> Producto:
    consulta = (
        db.query(Producto)
        .options(joinedload(Producto.categoria))
        .filter(Producto.id == producto_id)
    )
    if not incluir_inactivos:
        consulta = consulta.filter(Producto.activo.is_(True))

    producto = consulta.first()
    if not producto:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Producto no encontrado",
        )
    return producto


def validar_categoria_activa(db: Session, categoria_id: int) -> Categoria:
    categoria = (
        db.query(Categoria)
        .filter(Categoria.id == categoria_id, Categoria.activa.is_(True))
        .first()
    )
    if not categoria:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="La categoria no existe o esta inactiva",
        )
    return categoria


@router.get("", response_model=list[ProductoResponse])
def listar_productos(
    incluir_inactivos: bool = Query(default=False),
    categoria_id: int | None = Query(default=None),
    db: Session = Depends(get_db),
):
    consulta = db.query(Producto).options(joinedload(Producto.categoria))

    if not incluir_inactivos:
        consulta = consulta.filter(Producto.activo.is_(True))
    if categoria_id is not None:
        consulta = consulta.filter(Producto.categoria_id == categoria_id)

    return consulta.order_by(Producto.nombre).all()


@router.get("/{producto_id}", response_model=ProductoResponse)
def obtener_producto(
    producto_id: int,
    incluir_inactivos: bool = Query(default=False),
    db: Session = Depends(get_db),
):
    return obtener_producto_o_404(db, producto_id, incluir_inactivos)


@router.post(
    "",
    response_model=ProductoResponse,
    status_code=status.HTTP_201_CREATED,
)
def crear_producto(producto: ProductoCreate, db: Session = Depends(get_db)):
    validar_categoria_activa(db, producto.categoria_id)

    nuevo_producto = Producto(**producto.model_dump())
    db.add(nuevo_producto)
    db.commit()
    db.refresh(nuevo_producto)
    return nuevo_producto


@router.put("/{producto_id}", response_model=ProductoResponse)
def actualizar_producto(
    producto_id: int,
    producto_datos: ProductoUpdate,
    db: Session = Depends(get_db),
):
    producto = obtener_producto_o_404(db, producto_id)
    datos = producto_datos.model_dump(exclude_unset=True)

    if "categoria_id" in datos:
        validar_categoria_activa(db, datos["categoria_id"])

    for campo, valor in datos.items():
        setattr(producto, campo, valor)

    producto.fecha_actualizacion = datetime.utcnow()
    db.commit()
    db.refresh(producto)
    return producto


@router.delete("/{producto_id}")
def eliminar_producto(producto_id: int, db: Session = Depends(get_db)):
    producto = obtener_producto_o_404(db, producto_id)
    producto.activo = False
    producto.fecha_actualizacion = datetime.utcnow()
    db.commit()
    return {"message": "Producto desactivado correctamente"}
