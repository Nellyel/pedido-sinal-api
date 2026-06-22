def montar_mensagem_pedido_criado(pedido: dict) -> dict:
    return {
        "evento": "PEDIDO_CRIADO",
        "versao": "1.0",
        "origem": "pedido-sinal-api",
        "pedido_id": pedido["id"],
        "codigo_rastreio": pedido["codigo_rastreio"],
        "status": pedido["status"]
    }


def montar_evento_kafka_pedido_criado(pedido: dict) -> dict:
    return {
        "evento": "PEDIDO_CRIADO",
        "versao": "1.0",
        "origem": "pedido-sinal-api",
        "pedido": {
            "id": pedido["id"],
            "codigo_rastreio": pedido["codigo_rastreio"],
            "nome_cliente": pedido["nome_cliente"],
            "nome_produto": pedido["nome_produto"],
            "quantidade": pedido["quantidade"],
            "status": pedido["status"],
            "criado_em": pedido["criado_em"].isoformat()
        }
    }