from fastapi import FastAPI
from app.routes.pedidos_routes import router as pedidos_router

app = FastAPI(
    title="Pedido Sinal API",
    description="API de gerenciamento de pedidos com MongoDB, RabbitMQ e Kafka.",
    version="1.0.0"
)


@app.get("/")
def raiz():
    return {
        "mensagem": "Pedido Sinal API ativa",
        "documentacao": "/docs"
    }


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "servico": "pedido-sinal-api"
    }


app.include_router(pedidos_router)