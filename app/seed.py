from sqlalchemy.orm import Session

from app.models.categoria import Categoria
from app.models.producto import Producto


CATEGORIAS_INICIALES = [
    {
        "nombre": "Sesiones fotográficas",
        "descripcion": "Servicios de sesiones fotográficas profesionales.",
    },
    {
        "nombre": "Impresiones",
        "descripcion": "Impresiones fotográficas en diferentes tamaños.",
    },
    {
        "nombre": "Álbumes",
        "descripcion": "Álbumes fotográficos personalizados.",
    },
    {
        "nombre": "Marcos",
        "descripcion": "Marcos y accesorios para fotografías impresas.",
    },
    {
        "nombre": "Servicios digitales",
        "descripcion": "Servicios de edición y entrega digital.",
    },
]


PRODUCTOS_INICIALES = [
    {
        "nombre": "Sesión individual",
        "categoria": "Sesiones fotográficas",
        "descripcion": "Sesión fotográfica individual en estudio.",
        "precio": 750,
        "stock": 10,
        "imagen_url": "assets/img/productos/sesion-individual.jpg",
    },
    {
        "nombre": "Sesión familiar",
        "categoria": "Sesiones fotográficas",
        "descripcion": "Sesión fotográfica para familias en estudio o locación.",
        "precio": 1200,
        "stock": 8,
        "imagen_url": "assets/img/productos/sesion-familiar.jpg",
    },
    {
        "nombre": "Paquete XV años",
        "categoria": "Sesiones fotográficas",
        "descripcion": "Paquete fotográfico para evento de XV años.",
        "precio": 4500,
        "stock": 5,
        "imagen_url": "assets/img/productos/paquete-xv.jpg",
    },
    {
        "nombre": "Sesión de graduación",
        "categoria": "Sesiones fotográficas",
        "descripcion": "Sesión profesional para graduación.",
        "precio": 950,
        "stock": 12,
        "imagen_url": "assets/img/productos/graduacion.jpg",
    },
    {
        "nombre": "Impresión 4x6",
        "categoria": "Impresiones",
        "descripcion": "Impresión fotográfica tamaño 4x6 pulgadas.",
        "precio": 12,
        "stock": 200,
        "imagen_url": "assets/img/productos/impresion-4x6.jpg",
    },
    {
        "nombre": "Impresión tamaño póster",
        "categoria": "Impresiones",
        "descripcion": "Impresión fotográfica en tamaño póster.",
        "precio": 180,
        "stock": 40,
        "imagen_url": "assets/img/productos/poster.jpg",
    },
    {
        "nombre": "Álbum personalizado",
        "categoria": "Álbumes",
        "descripcion": "Álbum fotográfico personalizado con diseño especial.",
        "precio": 650,
        "stock": 20,
        "imagen_url": "assets/img/productos/album.jpg",
    },
    {
        "nombre": "Marco fotográfico",
        "categoria": "Marcos",
        "descripcion": "Marco decorativo para fotografía impresa.",
        "precio": 250,
        "stock": 30,
        "imagen_url": "assets/img/productos/marco.jpg",
    },
    {
        "nombre": "Retoque digital",
        "categoria": "Servicios digitales",
        "descripcion": "Servicio de edición y retoque digital profesional.",
        "precio": 150,
        "stock": 50,
        "imagen_url": "assets/img/productos/retoque.jpg",
    },
]


def cargar_datos_iniciales(db: Session) -> None:
    categorias_por_nombre = {}

    for categoria_datos in CATEGORIAS_INICIALES:
        categoria = (
            db.query(Categoria)
            .filter(Categoria.nombre == categoria_datos["nombre"])
            .first()
        )
        if not categoria:
            categoria = Categoria(**categoria_datos)
            db.add(categoria)
            db.flush()
        categorias_por_nombre[categoria.nombre] = categoria

    for producto_datos in PRODUCTOS_INICIALES:
        producto_existente = (
            db.query(Producto)
            .filter(Producto.nombre == producto_datos["nombre"])
            .first()
        )
        if producto_existente:
            continue

        categoria = categorias_por_nombre[producto_datos["categoria"]]
        nuevo_producto = Producto(
            nombre=producto_datos["nombre"],
            descripcion=producto_datos["descripcion"],
            precio=producto_datos["precio"],
            stock=producto_datos["stock"],
            imagen_url=producto_datos["imagen_url"],
            categoria_id=categoria.id,
        )
        db.add(nuevo_producto)

    db.commit()
