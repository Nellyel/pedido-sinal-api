# Pedido Sinal API

API desenvolvida com FastAPI para gerenciamento de pedidos em um cenário de comércio eletrônico.
A aplicação utiliza MongoDB como banco de dados NoSQL e publica eventos de criação de pedidos utilizando RabbitMQ e Kafka.

## Tecnologias utilizadas

* FastAPI
* MongoDB
* RabbitMQ
* Kafka
* Zookeeper
* Docker Compose
* Pytest

## Funcionalidades

* Cadastro de pedidos
* Listagem de pedidos cadastrados
* Armazenamento dos pedidos no MongoDB
* Publicação de mensagem no RabbitMQ ao criar pedido
* Publicação de evento no Kafka ao criar pedido

## Estrutura do pedido

Cada pedido possui:

* Identificador único
* Código de rastreio
* Nome do cliente
* Nome do produto
* Quantidade
* Status do pedido
* Data de criação

O status inicial de todo pedido é definido automaticamente como `PENDENTE`.

## Como executar o projeto

Com o Docker Desktop aberto, execute o comando abaixo na raiz do projeto:

```bash
docker compose up --build
```

A aplicação ficará disponível em:

```txt
http://127.0.0.1:8000
```

A documentação interativa da API pode ser acessada em:

```txt
http://127.0.0.1:8000/docs
```

## Endpoints

### Criar pedido

```http
POST /pedidos
```

Exemplo de corpo da requisição:

```json
{
  "nome_cliente": "Endriel",
  "nome_produto": "Mousepad Grande",
  "quantidade": 1
}
```

Exemplo de resposta:

```json
{
  "id": "uuid-gerado",
  "codigo_rastreio": "PS-2026-ABC12345",
  "nome_cliente": "Endriel",
  "nome_produto": "Mousepad Grande",
  "quantidade": 1,
  "status": "PENDENTE",
  "criado_em": "2026-06-22T18:17:08"
}
```

### Listar pedidos

```http
GET /pedidos
```

Retorna todos os pedidos cadastrados no MongoDB.

## RabbitMQ

O RabbitMQ pode ser acessado em:

```txt
http://localhost:15672
```

Credenciais padrão:

```txt
Usuário: guest
Senha: guest
```

Fila utilizada:

```txt
fila.pedidos.criados
```

Ao cadastrar um pedido, uma mensagem é publicada nessa fila.

## Kafka

Tópico utilizado:

```txt
topico.pedidos.criados
```

Para verificar os eventos publicados no Kafka, utilize:

```bash
docker exec -it pedido_sinal_kafka kafka-console-consumer --bootstrap-server localhost:9092 --topic topico.pedidos.criados --from-beginning
```

## Testes

Com os containers rodando, execute:

```bash
python -m pytest -v
```

Os testes validam o fluxo de cadastro e listagem de pedidos.

## Parar os containers

Para parar os serviços, use:

```bash
docker compose down
```

Caso queira remover também os volumes do banco de dados:

```bash
docker compose down -v
```

## Observação

A aplicação foi estruturada separando rotas, serviços, configurações, schemas, conexão com banco e mensageria para facilitar manutenção e organização do código.
