from datetime import datetime

from sqlalchemy import Column, Date, DateTime, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship

from app.database import Base


class Pedido(Base):
    __tablename__ = "pedidos"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    nombre_cliente = Column(String(150), nullable=False)
    telefono_cliente = Column(String(30), nullable=False)
    correo_cliente = Column(String(150), nullable=True)
    producto_id = Column(Integer, ForeignKey("productos.id"), nullable=False)
    cantidad = Column(Integer, nullable=False)
    fecha_evento = Column(Date, nullable=True)
    observaciones = Column(Text, nullable=True)
    estado = Column(String(20), default="pendiente", nullable=False)
    total_estimado = Column(Float, nullable=False)
    fecha_pedido = Column(DateTime, default=datetime.utcnow, nullable=False)

    producto = relationship("Producto", back_populates="pedidos")
