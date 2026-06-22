import json

from confluent_kafka import Producer

from app.config import KAFKA_BOOTSTRAP_SERVERS, KAFKA_TOPIC


def publicar_pedido_criado_kafka(evento: dict) -> None:
    produtor = Producer({
        "bootstrap.servers": KAFKA_BOOTSTRAP_SERVERS
    })

    produtor.produce(
        topic=KAFKA_TOPIC,
        key=evento["pedido"]["id"],
        value=json.dumps(evento)
    )

    produtor.flush()