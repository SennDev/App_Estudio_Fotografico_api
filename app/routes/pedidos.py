from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session, joinedload

from app.database import get_db
from app.models.pedido import Pedido
from app.models.producto import Producto
from app.schemas.pedido_schema import (
    PedidoCreate,
    PedidoEstadoUpdate,
    PedidoResponse,
)


router = APIRouter(prefix="/api/pedidos", tags=["Pedidos"])


def obtener_pedido_o_404(db: Session, pedido_id: int) -> Pedido:
    pedido = (
        db.query(Pedido)
        .options(joinedload(Pedido.producto).joinedload(Producto.categoria))
        .filter(Pedido.id == pedido_id)
        .first()
    )
    if not pedido:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Pedido no encontrado",
        )
    return pedido


@router.get("", response_model=list[PedidoResponse])
def listar_pedidos(db: Session = Depends(get_db)):
    return (
        db.query(Pedido)
        .options(joinedload(Pedido.producto).joinedload(Producto.categoria))
        .order_by(Pedido.fecha_pedido.desc())
        .all()
    )


@router.get("/{pedido_id}", response_model=PedidoResponse)
def obtener_pedido(pedido_id: int, db: Session = Depends(get_db)):
    return obtener_pedido_o_404(db, pedido_id)


@router.post(
    "",
    response_model=PedidoResponse,
    status_code=status.HTTP_201_CREATED,
)
def crear_pedido(pedido: PedidoCreate, db: Session = Depends(get_db)):
    producto = (
        db.query(Producto)
        .filter(Producto.id == pedido.producto_id, Producto.activo.is_(True))
        .first()
    )
    if not producto:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El producto no existe o esta inactivo",
        )

    nuevo_pedido = Pedido(
        **pedido.model_dump(),
        estado="pendiente",
        total_estimado=producto.precio * pedido.cantidad,
    )
    db.add(nuevo_pedido)
    db.commit()
    db.refresh(nuevo_pedido)
    return nuevo_pedido


@router.put("/{pedido_id}/estado", response_model=PedidoResponse)
def actualizar_estado_pedido(
    pedido_id: int,
    estado_datos: PedidoEstadoUpdate,
    db: Session = Depends(get_db),
):
    pedido = obtener_pedido_o_404(db, pedido_id)
    pedido.estado = estado_datos.estado
    db.commit()
    db.refresh(pedido)
    return pedido
