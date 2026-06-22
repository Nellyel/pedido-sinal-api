from datetime import datetime
from pydantic import BaseModel, Field


class PedidoEntrada(BaseModel):
    nome_cliente: str = Field(..., min_length=2)
    nome_produto: str = Field(..., min_length=2)
    quantidade: int = Field(..., gt=0)


class PedidoResposta(BaseModel):
    id: str
    codigo_rastreio: str
    nome_cliente: str
    nome_produto: str
    quantidade: int
    status: str
    criado_em: datetime