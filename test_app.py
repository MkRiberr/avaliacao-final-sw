import pytest
from app import create_app


@pytest.fixture
def client():
    app = create_app({"TESTING": True})
    with app.test_client() as client:
        yield client


@pytest.fixture
def auth_headers(client):
    resposta = client.post(
        "/login", json={"usuario": "aluno", "senha": "123456"}
    )
    assert resposta.status_code == 200
    token = resposta.get_json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_consulta_tarefas(client):
    resposta = client.get("/tarefas")
    assert resposta.status_code == 200
    assert isinstance(resposta.get_json(), list)
    assert resposta.get_json()[0]["titulo"] == "Estudar Flask"


def test_login_correto(client):
    resposta = client.post("/login", json={"usuario": "aluno", "senha": "123456"})
    assert resposta.status_code == 200
    token = resposta.get_json()["access_token"]
    assert isinstance(token, str)
    assert token != ""


def test_login_senha_incorreta(client):
    resposta = client.post("/login", json={"usuario": "aluno", "senha": "senha-errada"})
    assert resposta.status_code == 401
    assert "access_token" not in resposta.get_json()


def test_cadastro_sem_token(client):
    antes = client.get("/tarefas").get_json()
    resposta = client.post("/tarefas", json={"titulo": "Tarefa sem token"})
    assert resposta.status_code == 401
    depois = client.get("/tarefas").get_json()
    assert depois == antes


def test_cadastro_com_token(client, auth_headers):
    ids_existentes = [t["id"] for t in client.get("/tarefas").get_json()]
    resposta = client.post(
        "/tarefas", json={"titulo": "Revisar os testes da API"}, headers=auth_headers
    )
    assert resposta.status_code == 201
    tarefa = resposta.get_json()
    assert tarefa["titulo"] == "Revisar os testes da API"
    assert tarefa["situacao"] == "pendente"
    assert tarefa["id"] not in ids_existentes

    lista = client.get("/tarefas").get_json()
    assert tarefa in lista
    assert len(lista) == len(ids_existentes) + 1


@pytest.mark.parametrize("dados", [{}, {"titulo": ""}, {"titulo": "   "}])
def test_cadastro_titulo_vazio(client, auth_headers, dados):
    antes = client.get("/tarefas").get_json()
    resposta = client.post("/tarefas", json=dados, headers=auth_headers)
    assert resposta.status_code == 400
    depois = client.get("/tarefas").get_json()
    assert depois == antes
