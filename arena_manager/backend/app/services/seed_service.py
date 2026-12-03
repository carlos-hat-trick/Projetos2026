from datetime import date, datetime, timedelta
from app.extensions import db
from app.models import Usuario, Modalidade, Campeonato, Equipe, Atleta, Inscricao, Rodada, Partida, Estatistica
from app.services.classificacao_service import recalcular_classificacao

def carregar_dados_demo():
    if Usuario.query.filter_by(email="admin@arenamanager.dev").first():
        return
    usuario = Usuario(nome="Administrador Arena", email="admin@arenamanager.dev", papel="ADMIN")
    usuario.definir_senha("ArenaDemo2026!")
    db.session.add(usuario)
    futsal = Modalidade(nome="Futsal", descricao="Futebol em quadra", permite_empate=True)
    futebol = Modalidade(nome="Futebol", descricao="Futebol de campo", permite_empate=True)
    db.session.add_all([futsal, futebol]); db.session.flush()
    campeonato = Campeonato(nome="Copa Integração 2026",
        descricao="Campeonato demonstrativo de futsal com quatro equipes.",
        regulamento="Vitória: 3 pontos; empate: 1 ponto; derrota: 0 pontos.",
        data_inicio=date.today(), data_fim=date.today()+timedelta(days=30),
        local="Ginásio principal", status="EM_ANDAMENTO", pontos_vitoria=3,
        pontos_empate=1, pontos_derrota=0, publicado=True,
        modalidade_id=futsal.id, organizador_id=usuario.id)
    db.session.add(campeonato)
    equipes = [Equipe(nome=n, sigla=s, cidade="Blumenau") for n,s in [
        ("Leões da Quadra","LEO"),("Falcões FC","FAL"),
        ("Atlético Central","ATC"),("União Esportiva","UNI")]]
    db.session.add_all(equipes); db.session.flush()
    for equipe in equipes:
        db.session.add(Inscricao(campeonato_id=campeonato.id,equipe_id=equipe.id,status="APROVADA"))
        for i, nome in enumerate(["Alex Silva","Bruno Costa","Caio Mendes","Davi Rocha"], start=1):
            atleta=Atleta(nome=f"{nome} ({equipe.sigla})",numero_camisa=i,posicao="Jogador",equipe_id=equipe.id)
            db.session.add(atleta)
    rodada1=Rodada(campeonato_id=campeonato.id,numero=1,nome="Rodada de abertura")
    rodada2=Rodada(campeonato_id=campeonato.id,numero=2,nome="Segunda rodada")
    db.session.add_all([rodada1,rodada2]); db.session.flush()
    jogos=[(0,1,3,1,rodada1),(2,3,2,2,rodada1),(0,2,None,None,rodada2),(1,3,None,None,rodada2)]
    for a,b,pa,pb,rodada in jogos:
        finalizada=pa is not None
        db.session.add(Partida(campeonato_id=campeonato.id,rodada_id=rodada.id,
            equipe_casa_id=equipes[a].id,equipe_visitante_id=equipes[b].id,
            data_hora=datetime.now()+timedelta(days=2 if not finalizada else -2),
            local="Ginásio principal",placar_casa=pa,placar_visitante=pb,
            status="FINALIZADA" if finalizada else "AGENDADA"))
    db.session.commit()
    recalcular_classificacao(campeonato)
    db.session.add(Estatistica(campeonato_id=campeonato.id,equipe_id=equipes[0].id,
                               tipo="GOLS_MARCADOS",quantidade=3))
    db.session.commit()
