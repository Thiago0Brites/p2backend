import pytest


def test_listar_vazio(client):
    res = client.get("/produtos")
    assert res.status_code == 200
    assert res.json() == []


def test_criar_produto(client):
    res = client.post("/produtos", json={
        "nome": "Mouse",
        "preco": 50.0,
        "estoque": 10,
        "ativo": True
    })
    assert res.status_code == 201


def test_buscar_por_id(client, produto_existente):
    res = client.get(f"/produtos/{produto_existente['id']}")
    assert res.status_code == 200


def test_buscar_inexistente(client):
    res = client.get("/produtos/9999")
    assert res.status_code == 404


def test_deletar_produto(client, produto_existente):
    res = client.delete(f"/produtos/{produto_existente['id']}")
    assert res.status_code == 204


def test_deletar_inexistente(client):
    res = client.delete("/produtos/9999")
    assert res.status_code == 404


def test_deletar_e_confirmar(client, produto_existente):
    client.delete(f"/produtos/{produto_existente['id']}")
    res = client.get(f"/produtos/{produto_existente['id']}")
    assert res.status_code == 404


def test_produto_aparece_lista(client):
    client.post("/produtos", json={
        "nome": "Mouse",
        "preco": 50.0
    })
    res = client.get("/produtos")
    assert len(res.json()) >= 1


@pytest.mark.parametrize("payload", [
    {"nome": "", "preco": 10},
    {"nome": "A", "preco": 0},
    {"nome": "A", "preco": -5},
])
def test_validacao(client, payload):
    res = client.post("/produtos", json=payload)
    assert res.status_code == 422


def test_isolamento(client):
    res = client.get("/produtos")
    assert isinstance(res.json(), list)