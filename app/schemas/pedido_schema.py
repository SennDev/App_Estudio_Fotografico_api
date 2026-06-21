from datetime import date, datetime
from typing import Literal, Optional

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.producto_schema import ProductoResumen


EstadoPedido = Literal["pendiente", "confirmado", "cancelado", "entregado"]


class PedidoCreate(BaseModel):
    nombre_cliente: str = Field(..., min_length=2, max_length=150)
    telefono_cliente: str = Field(..., min_length=7, max_length=30)
    correo_cliente: Optional[str] = Field(default=None, max_length=150)
    producto_id: int
    cantidad: int = Field(..., ge=1)
    fecha_evento: Optional[date] = None
    observaciones: Optional[str] = None


class PedidoResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nombre_cliente: str
    telefono_cliente: str
    correo_cliente: Optional[str] = None
    producto_id: int
    cantidad: int
    fecha_evento: Optional[date] = None
    observaciones: Optional[str] = None
    estado: str
    total_estimado: float
    fecha_pedido: datetime
    producto: Optional[ProductoResumen] = None


class PedidoEstadoUpdate(BaseModel):
    estado: EstadoPedido
