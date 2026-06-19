import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from main import app
from app.database import Base, get_db

DATABASE_URL_TEST = "postgresql://postgres:postgres@localhost:5433/produtos_test_db"

engine = create_engine(DATABASE_URL_TEST)
TestingSessionLocal = sessionmaker(bind=engine)


@pytest.fixture(scope="function")
def client():
    Base.metadata.create_all(bind=engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as c:
        yield c

    Base.metadata.drop_all(bind=engine)
    app.dependency_overrides.clear()


@pytest.fixture
def produto_existente(client):
    res = client.post("/produtos", json={
        "nome": "Teclado",
        "preco": 100.0,
        "estoque": 5,
        "ativo": True
    })
    return res.json()