from fastapi.testclient import TestClient

from app.main import app


def test_fluxo_cadastrar_e_listar_pedido():
    with TestClient(app) as client:
        pedido = {
            "nome_cliente": "Cliente Teste",
            "nome_produto": "Produto Teste",
            "quantidade": 2
        }

        resposta_cadastro = client.post("/pedidos", json=pedido)

        assert resposta_cadastro.status_code == 201

        pedido_criado = resposta_cadastro.json()

        assert "id" in pedido_criado
        assert "codigo_rastreio" in pedido_criado
        assert pedido_criado["nome_cliente"] == pedido["nome_cliente"]
        assert pedido_criado["nome_produto"] == pedido["nome_produto"]
        assert pedido_criado["quantidade"] == pedido["quantidade"]
        assert pedido_criado["status"] == "PENDENTE"
        assert "criado_em" in pedido_criado

        resposta_listagem = client.get("/pedidos")

        assert resposta_listagem.status_code == 200

        pedidos = resposta_listagem.json()

        assert isinstance(pedidos, list)

        pedido_encontrado = any(
            item["id"] == pedido_criado["id"]
            for item in pedidos
        )

        assert pedido_encontrado is True