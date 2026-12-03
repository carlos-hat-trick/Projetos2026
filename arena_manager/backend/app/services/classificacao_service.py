from app.extensions import db
from app.models import Classificacao, Inscricao, Partida


def recalcular_classificacao(campeonato):
    registros = {}
    inscricoes = Inscricao.query.filter_by(campeonato_id=campeonato.id, status="APROVADA").all()
    for inscricao in inscricoes:
        registros[inscricao.equipe_id] = {
            "equipe_id": inscricao.equipe_id, "jogos": 0, "vitorias": 0, "empates": 0,
            "derrotas": 0, "pontos_pro": 0, "pontos_contra": 0, "saldo": 0, "pontos": 0
        }

    partidas = Partida.query.filter_by(campeonato_id=campeonato.id, status="FINALIZADA").all()
    for partida in partidas:
        casa, fora = partida.equipe_casa_id, partida.equipe_visitante_id
        if casa not in registros or fora not in registros:
            continue
        pc, pf = partida.placar_casa, partida.placar_visitante
        a, b = registros[casa], registros[fora]
        a["jogos"] += 1; b["jogos"] += 1
        a["pontos_pro"] += pc; a["pontos_contra"] += pf
        b["pontos_pro"] += pf; b["pontos_contra"] += pc
        if pc > pf:
            a["vitorias"] += 1; b["derrotas"] += 1
            a["pontos"] += campeonato.pontos_vitoria; b["pontos"] += campeonato.pontos_derrota
        elif pc < pf:
            b["vitorias"] += 1; a["derrotas"] += 1
            b["pontos"] += campeonato.pontos_vitoria; a["pontos"] += campeonato.pontos_derrota
        else:
            a["empates"] += 1; b["empates"] += 1
            a["pontos"] += campeonato.pontos_empate; b["pontos"] += campeonato.pontos_empate

    Classificacao.query.filter_by(campeonato_id=campeonato.id).delete()
    for dados in registros.values():
        dados["saldo"] = dados["pontos_pro"] - dados["pontos_contra"]
        db.session.add(Classificacao(campeonato_id=campeonato.id, **dados))
    db.session.commit()
    return sorted(registros.values(), key=lambda x: (-x["pontos"], -x["saldo"], -x["pontos_pro"]))
