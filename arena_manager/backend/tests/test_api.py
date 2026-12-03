import pytest
from app import create_app
from app.extensions import db
from app.models import Usuario, Modalidade, Campeonato, Equipe, Inscricao, Rodada, Partida

@pytest.fixture()
def client():
    app = create_app()
    app.config.update(TESTING=True, SQLALCHEMY_DATABASE_URI="sqlite://")
    with app.app_context():
        db.create_all()
        user = Usuario(nome="Teste", email="teste@example.com", papel="ADMIN")
        user.definir_senha("SenhaForte123")
        mod = Modalidade(nome="Futsal", permite_empate=True)
        db.session.add_all([user, mod]); db.session.flush()
        camp = Campeonato(nome="Teste Cup", modalidade_id=mod.id, organizador_id=user.id, publicado=True)
        a, b = Equipe(nome="Time A"), Equipe(nome="Time B")
        db.session.add_all([camp, a, b]); db.session.flush()
        db.session.add_all([Inscricao(campeonato_id=camp.id,equipe_id=a.id),Inscricao(campeonato_id=camp.id,equipe_id=b.id)])
        db.session.commit()
        yield app.test_client()
        db.session.remove()
        db.drop_all()

def test_health(client):
    assert client.get("/api/health").status_code == 200

def test_login_and_public_championship(client):
    response = client.post("/api/auth/login", json={"email":"teste@example.com","senha":"SenhaForte123"})
    assert response.status_code == 200
    assert response.json["access_token"]
    assert client.get("/api/campeonatos").status_code == 200


def test_resultado_recalcula_classificacao(client):
    login = client.post("/api/auth/login", json={"email":"teste@example.com","senha":"SenhaForte123"})
    token = login.json["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    campeonato = client.get("/api/campeonatos").json[0]
    equipes = client.get("/api/equipes").json
    partida = client.post(
        f"/api/campeonatos/{campeonato['id']}/partidas",
        headers=headers,
        json={"equipe_casa_id": equipes[0]["id"], "equipe_visitante_id": equipes[1]["id"]},
    )
    assert partida.status_code == 201

    resultado = client.patch(
        f"/api/partidas/{partida.json['id']}/resultado",
        headers=headers,
        json={"placar_casa": 2, "placar_visitante": 0},
    )
    assert resultado.status_code == 200

    classificacao = client.get(f"/api/campeonatos/{campeonato['id']}/classificacao")
    assert classificacao.status_code == 200
    assert classificacao.json[0]["jogos"] == 1
