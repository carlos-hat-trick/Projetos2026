from app import create_app
from app.extensions import db
from app.models import Usuario, Modalidade, Campeonato, Equipe, Inscricao, Rodada, Partida
from app.services.classificacao_service import recalcular_classificacao


def test_classificacao_calcula_pontos_saldo_e_jogos():
    app = create_app()
    app.config.update(TESTING=True, SQLALCHEMY_DATABASE_URI="sqlite://")

    with app.app_context():
        db.create_all()
        organizador = Usuario(nome="Organizador", email="org@example.com", papel="ADMIN")
        organizador.definir_senha("SenhaForte123")
        modalidade = Modalidade(nome="Futsal", permite_empate=True)
        db.session.add_all([organizador, modalidade])
        db.session.flush()

        campeonato = Campeonato(
            nome="Copa Teste",
            modalidade_id=modalidade.id,
            organizador_id=organizador.id,
            publicado=True,
            pontos_vitoria=3,
            pontos_empate=1,
            pontos_derrota=0,
        )
        casa = Equipe(nome="Time Casa")
        fora = Equipe(nome="Time Fora")
        db.session.add_all([campeonato, casa, fora])
        db.session.flush()
        db.session.add_all([
            Inscricao(campeonato_id=campeonato.id, equipe_id=casa.id),
            Inscricao(campeonato_id=campeonato.id, equipe_id=fora.id),
        ])
        db.session.flush()
        partida = Partida(
            campeonato_id=campeonato.id,
            equipe_casa_id=casa.id,
            equipe_visitante_id=fora.id,
            placar_casa=4,
            placar_visitante=1,
            status="FINALIZADA",
        )
        db.session.add(partida)
        db.session.commit()

        tabela = recalcular_classificacao(campeonato)

        assert tabela[0]["equipe_id"] == casa.id
        assert tabela[0]["jogos"] == 1
        assert tabela[0]["vitorias"] == 1
        assert tabela[0]["pontos"] == 3
        assert tabela[0]["saldo"] == 3
        db.session.remove()
        db.drop_all()
