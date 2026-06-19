# 🚀 API de Produtos - FastAPI + PostgreSQL + Pytest

Este projeto foi desenvolvido para a disciplina de Desenvolvimento de APIs com FastAPI.

A aplicação consiste em uma API REST para gerenciamento de produtos de um e-commerce, utilizando PostgreSQL via Docker e testes automatizados com Pytest.

---

# 🧠 Tecnologias utilizadas

- FastAPI
- SQLAlchemy ORM
- Pydantic
- PostgreSQL
- Docker / Docker Compose
- Pytest
- TestClient (FastAPI)

---

# 📦 Funcionalidades da API

- Criar produtos
- Listar produtos
- Buscar produto por ID
- Deletar produtos

---

# 📌 Endpoints

## GET /produtos
Lista todos os produtos

## POST /produtos
Cria um novo produto

Body:
```json
{
  "nome": "Mouse",
  "preco": 50.0,
  "estoque": 10,
  "ativo": true
}