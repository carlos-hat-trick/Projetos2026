from datetime import datetime, date
from sqlalchemy import or_
from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from sqlalchemy.exc import IntegrityError
from app.extensions import db
from app.models import *
from app.services.classificacao_service import recalcular_classificacao

api = Blueprint("api", __name__, url_prefix="/api")


def erro(mensagem, status=400):
    return jsonify({"erro": mensagem}), status


def usuario_atual():
    return db.session.get(Usuario, int(get_jwt_identity()))


def autorizado(campeonato):
    user = usuario_atual()
    return user and (user.papel == "ADMIN" or campeonato.organizador_id == user.id)


@api.get("/health")
def health():
    return jsonify({"status": "ok", "sistema": "Arena Manager"})


@api.post("/auth/register")
def registrar():
    dados = request.get_json() or {}
    if not dados.get("nome") or not dados.get("email") or len(dados.get("senha", "")) < 8:
        return erro("Informe nome, e-mail e senha com pelo menos 8 caracteres.")
    if Usuario.query.filter_by(email=dados["email"].lower()).first():
        return erro("E-mail já cadastrado.", 409)
    user = Usuario(nome=dados["nome"], email=dados["email"].lower(), papel="ORGANIZADOR")
    user.definir_senha(dados["senha"])
    db.session.add(user); db.session.commit()
    return jsonify(user.to_dict()), 201


@api.post("/auth/login")
def login():
    dados = request.get_json() or {}
    user = Usuario.query.filter_by(email=(dados.get("email") or "").lower()).first()
    if not user or not user.ativo or not user.verificar_senha(dados.get("senha", "")):
        return erro("E-mail ou senha inválidos.", 401)
    return jsonify({"access_token": create_access_token(identity=str(user.id)), "usuario": user.to_dict()})


@api.get("/auth/me")
@jwt_required()
def me():
    return jsonify(usuario_atual().to_dict())


@api.get("/modalidades")
def listar_modalidades():
    return jsonify([m.to_dict() for m in Modalidade.query.filter_by(ativa=True).order_by(Modalidade.nome).all()])


@api.post("/modalidades")
@jwt_required()
def criar_modalidade():
    user = usuario_atual()
    if user.papel != "ADMIN": return erro("Apenas administradores podem cadastrar modalidades.", 403)
    d = request.get_json() or {}
    if not d.get("nome"): return erro("Nome obrigatório.")
    m = Modalidade(nome=d["nome"], descricao=d.get("descricao"), permite_empate=d.get("permite_empate", True))
    db.session.add(m)
    try: db.session.commit()
    except IntegrityError: db.session.rollback(); return erro("Modalidade já cadastrada.", 409)
    return jsonify(m.to_dict()), 201


@api.get("/campeonatos")
def listar_campeonatos():
    query = Campeonato.query.filter_by(publicado=True)
    return jsonify([c.to_dict() for c in query.order_by(Campeonato.id.desc()).all()])


@api.get("/admin/campeonatos")
@jwt_required()
def listar_todos_campeonatos():
    user = usuario_atual()
    query = Campeonato.query if user.papel == "ADMIN" else Campeonato.query.filter_by(organizador_id=user.id)
    return jsonify([c.to_dict() for c in query.order_by(Campeonato.id.desc()).all()])


@api.post("/campeonatos")
@jwt_required()
def criar_campeonato():
    d = request.get_json() or {}; user = usuario_atual()
    obrigatorios = ["nome", "modalidade_id"]
    if any(not d.get(k) for k in obrigatorios): return erro("Nome e modalidade são obrigatórios.")
    try:
        modalidade_id = int(d["modalidade_id"])
    except (TypeError, ValueError):
        return erro("Modalidade inválida.")
    if not db.session.get(Modalidade, modalidade_id): return erro("Modalidade não encontrada.", 404)
    publicado = d.get("publicado", False)
    if isinstance(publicado, str):
        publicado = publicado.strip().lower() in ("1", "true", "sim", "on")
    c = Campeonato(nome=d["nome"], descricao=d.get("descricao"), regulamento=d.get("regulamento"),
        local=d.get("local"), modalidade_id=modalidade_id, organizador_id=user.id,
        pontos_vitoria=int(d.get("pontos_vitoria",3)), pontos_empate=int(d.get("pontos_empate",1)),
        pontos_derrota=int(d.get("pontos_derrota",0)), publicado=publicado,
        status=d.get("status","RASCUNHO"))
    for campo in ["data_inicio","data_fim"]:
        if d.get(campo): setattr(c, campo, date.fromisoformat(d[campo]))
    db.session.add(c); db.session.commit()
    return jsonify(c.to_dict()), 201


@api.get("/campeonatos/<int:cid>")
def detalhe_campeonato(cid):
    c = db.session.get(Campeonato, cid)
    if not c: return erro("Campeonato não encontrado.",404)
    if not c.publicado:
        try:
            user = usuario_atual()
        except Exception:
            user = None
        if not user or not autorizado(c): return erro("Campeonato não publicado.",403)
    return jsonify(c.to_dict())


@api.put("/campeonatos/<int:cid>")
@jwt_required()
def atualizar_campeonato(cid):
    c = db.session.get(Campeonato,cid)
    if not c: return erro("Campeonato não encontrado.",404)
    if not autorizado(c): return erro("Sem permissão.",403)
    d=request.get_json() or {}
    campos=["nome","descricao","regulamento","local","status","publicado","pontos_vitoria","pontos_empate","pontos_derrota"]
    for campo in campos:
        if campo in d: setattr(c,campo,d[campo])
    for campo in ["data_inicio","data_fim"]:
        if campo in d: setattr(c,campo,date.fromisoformat(d[campo]) if d[campo] else None)
    db.session.commit(); return jsonify(c.to_dict())


@api.get("/equipes")
def listar_equipes():
    return jsonify([e.to_dict() for e in Equipe.query.order_by(Equipe.nome).all()])


@api.post("/equipes")
@jwt_required()
def criar_equipe():
    d=request.get_json() or {}
    if not d.get("nome"): return erro("Nome da equipe obrigatório.")
    e=Equipe(nome=d["nome"],sigla=d.get("sigla"),cidade=d.get("cidade"),escudo_url=d.get("escudo_url"))
    db.session.add(e); db.session.commit(); return jsonify(e.to_dict()),201


@api.get("/equipes/<int:eid>/atletas")
def listar_atletas(eid):
    if not db.session.get(Equipe,eid): return erro("Equipe não encontrada.",404)
    return jsonify([a.to_dict() for a in Atleta.query.filter_by(equipe_id=eid).order_by(Atleta.nome).all()])


@api.get("/atletas")
def listar_todos_atletas():
    return jsonify([a.to_dict() for a in Atleta.query.order_by(Atleta.nome).all()])


@api.post("/equipes/<int:eid>/atletas")
@jwt_required()
def criar_atleta(eid):
    if not db.session.get(Equipe,eid): return erro("Equipe não encontrada.",404)
    d=request.get_json() or {}
    if not d.get("nome"): return erro("Nome do atleta obrigatório.")
    a=Atleta(nome=d["nome"],numero_camisa=d.get("numero_camisa"),posicao=d.get("posicao"),equipe_id=eid)
    db.session.add(a); db.session.commit(); return jsonify(a.to_dict()),201


@api.post("/campeonatos/<int:cid>/inscricoes")
@jwt_required()
def inscrever_equipe(cid):
    c=db.session.get(Campeonato,cid); d=request.get_json() or {}
    if not c: return erro("Campeonato não encontrado.",404)
    if not autorizado(c): return erro("Sem permissão.",403)
    equipe=db.session.get(Equipe,d.get("equipe_id"))
    if not equipe: return erro("Equipe não encontrada.",404)
    ins=Inscricao(campeonato_id=cid,equipe_id=equipe.id,status=d.get("status","APROVADA"))
    db.session.add(ins)
    try: db.session.commit()
    except IntegrityError: db.session.rollback(); return erro("Equipe já inscrita.",409)
    recalcular_classificacao(c)
    return jsonify(ins.to_dict()),201


@api.get("/campeonatos/<int:cid>/inscricoes")
def listar_inscricoes(cid):
    return jsonify([i.to_dict() for i in Inscricao.query.filter_by(campeonato_id=cid).all()])


@api.post("/campeonatos/<int:cid>/rodadas")
@jwt_required()
def criar_rodada(cid):
    c=db.session.get(Campeonato,cid); d=request.get_json() or {}
    if not c: return erro("Campeonato não encontrado.",404)
    if not autorizado(c): return erro("Sem permissão.",403)
    if not d.get("numero"): return erro("Número da rodada obrigatório.")
    r=Rodada(campeonato_id=cid,numero=d["numero"],nome=d.get("nome"))
    db.session.add(r); db.session.commit(); return jsonify(r.to_dict()),201


@api.get("/campeonatos/<int:cid>/partidas")
def listar_partidas(cid):
    return jsonify([p.to_dict() for p in Partida.query.filter_by(campeonato_id=cid).order_by(Partida.data_hora).all()])


@api.post("/campeonatos/<int:cid>/partidas")
@jwt_required()
def criar_partida(cid):
    c=db.session.get(Campeonato,cid); d=request.get_json() or {}
    if not c: return erro("Campeonato não encontrado.",404)
    if not autorizado(c): return erro("Sem permissão.",403)
    casa=db.session.get(Equipe,d.get("equipe_casa_id")); fora=db.session.get(Equipe,d.get("equipe_visitante_id"))
    if not casa or not fora: return erro("Informe duas equipes existentes.")
    if casa.id==fora.id: return erro("Uma equipe não pode jogar contra ela mesma.")
    inscritos={i.equipe_id for i in Inscricao.query.filter_by(campeonato_id=cid,status="APROVADA").all()}
    if casa.id not in inscritos or fora.id not in inscritos: return erro("As duas equipes precisam estar inscritas.")
    p=Partida(campeonato_id=cid,rodada_id=d.get("rodada_id"),equipe_casa_id=casa.id,
        equipe_visitante_id=fora.id,local=d.get("local"),status="AGENDADA")
    if d.get("data_hora"): p.data_hora=datetime.fromisoformat(d["data_hora"])
    db.session.add(p); db.session.commit(); return jsonify(p.to_dict()),201


@api.patch("/partidas/<int:pid>/resultado")
@jwt_required()
def registrar_resultado(pid):
    p=db.session.get(Partida,pid); d=request.get_json() or {}
    if not p: return erro("Partida não encontrada.",404)
    if not autorizado(p.campeonato): return erro("Sem permissão.",403)
    try: pc,pf=int(d["placar_casa"]),int(d["placar_visitante"])
    except (KeyError,TypeError,ValueError): return erro("Informe os dois placares como números inteiros.")
    if pc<0 or pf<0: return erro("O placar não pode ser negativo.")
    if pc==pf and not p.campeonato.modalidade.permite_empate: return erro("Esta modalidade não permite empate.")
    p.placar_casa=pc; p.placar_visitante=pf; p.status="FINALIZADA"
    db.session.commit()
    recalcular_classificacao(p.campeonato)
    return jsonify(p.to_dict())


@api.get("/campeonatos/<int:cid>/classificacao")
def consultar_classificacao(cid):
    c=db.session.get(Campeonato,cid)
    if not c: return erro("Campeonato não encontrado.",404)
    rows=Classificacao.query.filter_by(campeonato_id=cid).all()
    rows.sort(key=lambda x:(-x.pontos,-x.saldo,-x.pontos_pro,x.equipe.nome if x.equipe else ""))
    return jsonify([r.to_dict() for r in rows])


@api.get("/campeonatos/<int:cid>/estatisticas")
def consultar_estatisticas(cid):
    if not db.session.get(Campeonato,cid): return erro("Campeonato não encontrado.",404)
    return jsonify([e.to_dict() for e in Estatistica.query.filter_by(campeonato_id=cid).all()])


# ----------------------- ADMINISTRAÇÃO E CRUD COMPLEMENTAR -----------------------

@api.delete("/campeonatos/<int:cid>")
@jwt_required()
def excluir_campeonato(cid):
    c = db.session.get(Campeonato, cid)
    if not c:
        return erro("Campeonato não encontrado.", 404)
    if not autorizado(c):
        return erro("Sem permissão.", 403)
    db.session.delete(c)
    db.session.commit()
    return jsonify({"mensagem": "Campeonato excluído."})


@api.delete("/equipes/<int:eid>")
@jwt_required()
def excluir_equipe(eid):
    e = db.session.get(Equipe, eid)
    if not e:
        return erro("Equipe não encontrada.", 404)
    if Inscricao.query.filter_by(equipe_id=eid).first():
        return erro("Não é possível excluir equipe vinculada a campeonatos.", 409)
    db.session.delete(e)
    db.session.commit()
    return jsonify({"mensagem": "Equipe excluída."})


@api.put("/equipes/<int:eid>")
@jwt_required()
def atualizar_equipe(eid):
    e = db.session.get(Equipe, eid)
    if not e:
        return erro("Equipe não encontrada.", 404)
    d = request.get_json() or {}
    for campo in ("nome", "sigla", "cidade", "escudo_url", "ativa"):
        if campo in d:
            setattr(e, campo, d[campo])
    if not e.nome:
        return erro("Nome da equipe é obrigatório.")
    db.session.commit()
    return jsonify(e.to_dict())


@api.put("/atletas/<int:aid>")
@jwt_required()
def atualizar_atleta(aid):
    a = db.session.get(Atleta, aid)
    if not a:
        return erro("Atleta não encontrado.", 404)
    d = request.get_json() or {}
    for campo in ("nome", "numero_camisa", "posicao"):
        if campo in d:
            setattr(a, campo, d[campo])
    if not a.nome:
        return erro("Nome do atleta é obrigatório.")
    db.session.commit()
    return jsonify(a.to_dict())


@api.delete("/atletas/<int:aid>")
@jwt_required()
def excluir_atleta(aid):
    a = db.session.get(Atleta, aid)
    if not a:
        return erro("Atleta não encontrado.", 404)
    if Estatistica.query.filter_by(atleta_id=aid).first():
        return erro("Atleta possui estatísticas vinculadas e não pode ser excluído.")
    db.session.delete(a)
    db.session.commit()
    return jsonify({"mensagem": "Atleta excluído."})


@api.delete("/partidas/<int:pid>")
@jwt_required()
def excluir_partida(pid):
    p = db.session.get(Partida, pid)
    if not p:
        return erro("Partida não encontrada.", 404)
    if not autorizado(p.campeonato):
        return erro("Sem permissão.", 403)
    campeonato = p.campeonato
    db.session.delete(p)
    db.session.commit()
    recalcular_classificacao(campeonato)
    return jsonify({"mensagem": "Partida excluída."})


@api.patch("/partidas/<int:pid>/agendar")
@jwt_required()
def agendar_partida(pid):
    p = db.session.get(Partida, pid)
    if not p:
        return erro("Partida não encontrada.", 404)
    if not autorizado(p.campeonato):
        return erro("Sem permissão.", 403)
    d = request.get_json() or {}
    if "data_hora" in d:
        p.data_hora = datetime.fromisoformat(d["data_hora"]) if d["data_hora"] else None
    if "local" in d:
        p.local = d["local"]
    if p.status == "FINALIZADA":
        p.status = "AGENDADA"
        p.placar_casa = None
        p.placar_visitante = None
    db.session.commit()
    recalcular_classificacao(p.campeonato)
    return jsonify(p.to_dict())


@api.delete("/campeonatos/<int:cid>/inscricoes/<int:iid>")
@jwt_required()
def cancelar_inscricao(cid, iid):
    c = db.session.get(Campeonato, cid)
    ins = db.session.get(Inscricao, iid)
    if not c or not ins or ins.campeonato_id != cid:
        return erro("Inscrição não encontrada.", 404)
    if not autorizado(c):
        return erro("Sem permissão.", 403)
    if Partida.query.filter(
        Partida.campeonato_id == cid,
        or_(Partida.equipe_casa_id == ins.equipe_id,
               Partida.equipe_visitante_id == ins.equipe_id)
    ).first():
        return erro("Equipe já possui partidas neste campeonato; não é possível cancelar.")
    db.session.delete(ins)
    db.session.commit()
    recalcular_classificacao(c)
    return jsonify({"mensagem": "Inscrição cancelada."})


@api.get("/dashboard")
@jwt_required()
def dashboard():
    user = usuario_atual()
    query = Campeonato.query if user.papel == "ADMIN" else Campeonato.query.filter_by(organizador_id=user.id)
    campeonatos = query.all()
    ids = [c.id for c in campeonatos]
    return jsonify({
        "campeonatos": len(campeonatos),
        "equipes": db.session.query(db.func.count(db.distinct(Inscricao.equipe_id))).filter(Inscricao.campeonato_id.in_(ids)).scalar() if ids else 0,
        "partidas": Partida.query.filter(Partida.campeonato_id.in_(ids)).count() if ids else 0,
        "partidas_finalizadas": Partida.query.filter(Partida.campeonato_id.in_(ids), Partida.status == "FINALIZADA").count() if ids else 0
    })


@api.get("/campeonatos/<int:cid>/rodadas")
def listar_rodadas(cid):
    if not db.session.get(Campeonato, cid):
        return erro("Campeonato não encontrado.", 404)
    return jsonify([r.to_dict() for r in Rodada.query.filter_by(campeonato_id=cid).order_by(Rodada.numero).all()])


@api.post("/campeonatos/<int:cid>/estatisticas")
@jwt_required()
def criar_estatistica(cid):
    c = db.session.get(Campeonato, cid)
    if not c:
        return erro("Campeonato não encontrado.", 404)
    if not autorizado(c):
        return erro("Sem permissão.", 403)
    d = request.get_json() or {}
    if not d.get("tipo") or int(d.get("quantidade", -1)) < 0:
        return erro("Informe tipo e quantidade não negativa.")
    e = Estatistica(campeonato_id=cid, equipe_id=d.get("equipe_id"),
                    atleta_id=d.get("atleta_id"), tipo=d["tipo"],
                    quantidade=int(d["quantidade"]))
    db.session.add(e)
    db.session.commit()
    return jsonify(e.to_dict()), 201
