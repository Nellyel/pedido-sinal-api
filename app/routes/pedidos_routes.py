from fastapi import APIRouter, status

from app.schemas import PedidoEntrada, PedidoResposta
from app.services.pedidos_service import criar_pedido, listar_pedidos


router = APIRouter(
    prefix="/pedidos",
    tags=["Pedidos"]
)


@router.post("", response_model=PedidoResposta, status_code=status.HTTP_201_CREATED)
async def cadastrar_pedido(pedido: PedidoEntrada):
    return await criar_pedido(pedido)


@router.get("", response_model=list[PedidoResposta])
async def consultar_pedidos():
    return await listar_pedidos()