from datetime import datetime, timezone
from uuid import uuid4

from app.database import pedidos_collection
from app.events import (
    montar_evento_kafka_pedido_criado,
    montar_mensagem_pedido_criado
)
from app.schemas import PedidoEntrada
from app.services.kafka_service import publicar_pedido_criado_kafka
from app.services.rabbitmq_service import publicar_pedido_criado_rabbitmq


def gerar_codigo_rastreio() -> str:
    ano_atual = datetime.now().year
    trecho_uuid = str(uuid4())[:8].upper()
    return f"PS-{ano_atual}-{trecho_uuid}"


async def criar_pedido(pedido: PedidoEntrada) -> dict:
    novo_pedido = {
        "id": str(uuid4()),
        "codigo_rastreio": gerar_codigo_rastreio(),
        "nome_cliente": pedido.nome_cliente,
        "nome_produto": pedido.nome_produto,
        "quantidade": pedido.quantidade,
        "status": "PENDENTE",
        "criado_em": datetime.now(timezone.utc)
    }

    await pedidos_collection.insert_one(novo_pedido)

    novo_pedido.pop("_id", None)

    mensagem_rabbitmq = montar_mensagem_pedido_criado(novo_pedido)
    publicar_pedido_criado_rabbitmq(mensagem_rabbitmq)

    evento_kafka = montar_evento_kafka_pedido_criado(novo_pedido)
    publicar_pedido_criado_kafka(evento_kafka)

    return novo_pedido


async def listar_pedidos() -> list:
    pedidos = []

    cursor = pedidos_collection.find({}, {"_id": 0})

    async for pedido in cursor:
        pedidos.append(pedido)

    return pedidos