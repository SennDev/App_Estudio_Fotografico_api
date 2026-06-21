from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.categoria import Categoria
from app.schemas.categoria_schema import (
    CategoriaCreate,
    CategoriaResponse,
    CategoriaUpdate,
)


router = APIRouter(prefix="/api/categorias", tags=["Categorias"])


def obtener_categoria_o_404(db: Session, categoria_id: int) -> Categoria:
    categoria = db.query(Categoria).filter(Categoria.id == categoria_id).first()
    if not categoria:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Categoria no encontrada",
        )
    return categoria


@router.get("", response_model=list[CategoriaResponse])
def listar_categorias(
    incluir_inactivas: bool = Query(default=False),
    db: Session = Depends(get_db),
):
    consulta = db.query(Categoria)
    if not incluir_inactivas:
        consulta = consulta.filter(Categoria.activa.is_(True))
    return consulta.order_by(Categoria.nombre).all()


@router.get("/{categoria_id}", response_model=CategoriaResponse)
def obtener_categoria(categoria_id: int, db: Session = Depends(get_db)):
    return obtener_categoria_o_404(db, categoria_id)


@router.post(
    "",
    response_model=CategoriaResponse,
    status_code=status.HTTP_201_CREATED,
)
def crear_categoria(categoria: CategoriaCreate, db: Session = Depends(get_db)):
    nombre_existente = (
        db.query(Categoria).filter(Categoria.nombre == categoria.nombre).first()
    )
    if nombre_existente:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Ya existe una categoria con ese nombre",
        )

    nueva_categoria = Categoria(**categoria.model_dump())
    db.add(nueva_categoria)
    db.commit()
    db.refresh(nueva_categoria)
    return nueva_categoria


@router.put("/{categoria_id}", response_model=CategoriaResponse)
def actualizar_categoria(
    categoria_id: int,
    categoria_datos: CategoriaUpdate,
    db: Session = Depends(get_db),
):
    categoria = obtener_categoria_o_404(db, categoria_id)
    datos = categoria_datos.model_dump(exclude_unset=True)

    if "nombre" in datos:
        nombre_existente = (
            db.query(Categoria)
            .filter(Categoria.nombre == datos["nombre"], Categoria.id != categoria_id)
            .first()
        )
        if nombre_existente:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Ya existe otra categoria con ese nombre",
            )

    for campo, valor in datos.items():
        setattr(categoria, campo, valor)

    db.commit()
    db.refresh(categoria)
    return categoria


@router.delete("/{categoria_id}")
def eliminar_categoria(categoria_id: int, db: Session = Depends(get_db)):
    categoria = obtener_categoria_o_404(db, categoria_id)
    categoria.activa = False
    db.commit()
    return {"message": "Categoria desactivada correctamente"}
