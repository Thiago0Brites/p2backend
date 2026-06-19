from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.models import Produto
from app.schemas import ProdutoCreate, ProdutoResponse
from app.dependencies import get_db

router = APIRouter()

@router.get(
    "/produtos",
    response_model=list[ProdutoResponse]
)
def listar_produtos(
    db: Session = Depends(get_db)
):
    return db.query(Produto).all()

@router.post(
    "/produtos",
    response_model=ProdutoResponse,
    status_code=201
)
def criar_produto(
    produto: ProdutoCreate,
    db: Session = Depends(get_db)
):
    novo_produto = Produto(
        **produto.model_dump()
    )

    db.add(novo_produto)

    db.commit()

    db.refresh(novo_produto)

    return novo_produto

@router.get(
    "/produtos/{produto_id}",
    response_model=ProdutoResponse
)
def buscar_produto(
    produto_id: int,
    db: Session = Depends(get_db)
):
    produto = (
        db.query(Produto)
        .filter(Produto.id == produto_id)
        .first()
    )

    if not produto:
        raise HTTPException(
            status_code=404,
            detail="Produto não encontrado"
        )

    return produto

@router.delete(
    "/produtos/{produto_id}",
    status_code=204
)
def deletar_produto(
    produto_id: int,
    db: Session = Depends(get_db)
):
    produto = (
        db.query(Produto)
        .filter(Produto.id == produto_id)
        .first()
    )

    if not produto:
        raise HTTPException(
            status_code=404,
            detail="Produto não encontrado"
        )

    db.delete(produto)

    db.commit()