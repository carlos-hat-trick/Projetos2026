from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from app.extensions import db


class Usuario(db.Model):
    __tablename__ = "usuarios"
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(180), unique=True, nullable=False, index=True)
    senha_hash = db.Column(db.String(255), nullable=False)
    papel = db.Column(db.String(20), nullable=False, default="ORGANIZADOR")
    ativo = db.Column(db.Boolean, default=True, nullable=False)
    criado_em = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    campeonatos = db.relationship("Campeonato", back_populates="organizador")

    def definir_senha(self, senha):
        self.senha_hash = generate_password_hash(senha)

    def verificar_senha(self, senha):
        return check_password_hash(self.senha_hash, senha)

    def to_dict(self):
        return {"id": self.id, "nome": self.nome, "email": self.email, "papel": self.papel}


class Modalidade(db.Model):
    __tablename__ = "modalidades"
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(80), unique=True, nullable=False)
    descricao = db.Column(db.Text)
    permite_empate = db.Column(db.Boolean, default=True, nullable=False)
    ativa = db.Column(db.Boolean, default=True, nullable=False)
    campeonatos = db.relationship("Campeonato", back_populates="modalidade")

    def to_dict(self):
        return {"id": self.id, "nome": self.nome, "descricao": self.descricao,
                "permite_empate": self.permite_empate, "ativa": self.ativa}


class Campeonato(db.Model):
    __tablename__ = "campeonatos"
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(140), nullable=False)
    descricao = db.Column(db.Text)
    regulamento = db.Column(db.Text)
    data_inicio = db.Column(db.Date)
    data_fim = db.Column(db.Date)
    local = db.Column(db.String(160))
    status = db.Column(db.String(30), default="RASCUNHO", nullable=False)
    pontos_vitoria = db.Column(db.Integer, default=3, nullable=False)
    pontos_empate = db.Column(db.Integer, default=1, nullable=False)
    pontos_derrota = db.Column(db.Integer, default=0, nullable=False)
    publicado = db.Column(db.Boolean, default=False, nullable=False)
    modalidade_id = db.Column(db.Integer, db.ForeignKey("modalidades.id"), nullable=False)
    organizador_id = db.Column(db.Integer, db.ForeignKey("usuarios.id"), nullable=False)
    modalidade = db.relationship("Modalidade", back_populates="campeonatos")
    organizador = db.relationship("Usuario", back_populates="campeonatos")
    inscricoes = db.relationship("Inscricao", back_populates="campeonato", cascade="all, delete-orphan")
    rodadas = db.relationship("Rodada", back_populates="campeonato", cascade="all, delete-orphan")
    partidas = db.relationship("Partida", back_populates="campeonato", cascade="all, delete-orphan")
    classificacoes = db.relationship("Classificacao", back_populates="campeonato", cascade="all, delete-orphan")
    estatisticas = db.relationship("Estatistica", back_populates="campeonato", cascade="all, delete-orphan")

    def to_dict(self):
        return {"id": self.id, "nome": self.nome, "descricao": self.descricao,
                "regulamento": self.regulamento, "data_inicio": self.data_inicio.isoformat() if self.data_inicio else None,
                "data_fim": self.data_fim.isoformat() if self.data_fim else None, "local": self.local,
                "status": self.status, "pontos_vitoria": self.pontos_vitoria,
                "pontos_empate": self.pontos_empate, "pontos_derrota": self.pontos_derrota,
                "publicado": self.publicado, "modalidade_id": self.modalidade_id,
                "modalidade": self.modalidade.nome if self.modalidade else None,
                "organizador_id": self.organizador_id}


class Equipe(db.Model):
    __tablename__ = "equipes"
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(120), nullable=False)
    sigla = db.Column(db.String(12))
    cidade = db.Column(db.String(100))
    escudo_url = db.Column(db.String(500))
    ativa = db.Column(db.Boolean, default=True, nullable=False)
    atletas = db.relationship("Atleta", back_populates="equipe", cascade="all, delete-orphan")
    inscricoes = db.relationship("Inscricao", back_populates="equipe")
    def to_dict(self):
        return {"id": self.id, "nome": self.nome, "sigla": self.sigla, "cidade": self.cidade,
                "escudo_url": self.escudo_url, "ativa": self.ativa,
                "total_atletas": len(self.atletas)}


class Atleta(db.Model):
    __tablename__ = "atletas"
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(120), nullable=False)
    numero_camisa = db.Column(db.Integer)
    posicao = db.Column(db.String(60))
    data_nascimento = db.Column(db.Date)
    equipe_id = db.Column(db.Integer, db.ForeignKey("equipes.id"), nullable=False)
    equipe = db.relationship("Equipe", back_populates="atletas")
    def to_dict(self):
        return {"id": self.id, "nome": self.nome, "numero_camisa": self.numero_camisa,
                "posicao": self.posicao, "equipe_id": self.equipe_id,
                "equipe": self.equipe.nome if self.equipe else None}


class Inscricao(db.Model):
    __tablename__ = "inscricoes"
    __table_args__ = (db.UniqueConstraint("campeonato_id", "equipe_id", name="uq_inscricao_campeonato_equipe"),)
    id = db.Column(db.Integer, primary_key=True)
    campeonato_id = db.Column(db.Integer, db.ForeignKey("campeonatos.id"), nullable=False)
    equipe_id = db.Column(db.Integer, db.ForeignKey("equipes.id"), nullable=False)
    data_inscricao = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    status = db.Column(db.String(20), default="APROVADA", nullable=False)
    campeonato = db.relationship("Campeonato", back_populates="inscricoes")
    equipe = db.relationship("Equipe", back_populates="inscricoes")
    def to_dict(self):
        return {"id": self.id, "campeonato_id": self.campeonato_id, "equipe_id": self.equipe_id,
                "equipe": self.equipe.nome if self.equipe else None, "status": self.status,
                "data_inscricao": self.data_inscricao.isoformat()}


class Rodada(db.Model):
    __tablename__ = "rodadas"
    id = db.Column(db.Integer, primary_key=True)
    campeonato_id = db.Column(db.Integer, db.ForeignKey("campeonatos.id"), nullable=False)
    numero = db.Column(db.Integer, nullable=False)
    nome = db.Column(db.String(100))
    data_inicio = db.Column(db.Date)
    data_fim = db.Column(db.Date)
    campeonato = db.relationship("Campeonato", back_populates="rodadas")
    partidas = db.relationship("Partida", back_populates="rodada")
    def to_dict(self):
        return {"id": self.id, "campeonato_id": self.campeonato_id, "numero": self.numero,
                "nome": self.nome, "data_inicio": self.data_inicio.isoformat() if self.data_inicio else None,
                "data_fim": self.data_fim.isoformat() if self.data_fim else None}


class Partida(db.Model):
    __tablename__ = "partidas"
    id = db.Column(db.Integer, primary_key=True)
    campeonato_id = db.Column(db.Integer, db.ForeignKey("campeonatos.id"), nullable=False)
    rodada_id = db.Column(db.Integer, db.ForeignKey("rodadas.id"))
    equipe_casa_id = db.Column(db.Integer, db.ForeignKey("equipes.id"), nullable=False)
    equipe_visitante_id = db.Column(db.Integer, db.ForeignKey("equipes.id"), nullable=False)
    data_hora = db.Column(db.DateTime)
    local = db.Column(db.String(160))
    placar_casa = db.Column(db.Integer)
    placar_visitante = db.Column(db.Integer)
    status = db.Column(db.String(25), default="AGENDADA", nullable=False)
    campeonato = db.relationship("Campeonato", back_populates="partidas")
    rodada = db.relationship("Rodada", back_populates="partidas")
    equipe_casa = db.relationship("Equipe", foreign_keys=[equipe_casa_id])
    equipe_visitante = db.relationship("Equipe", foreign_keys=[equipe_visitante_id])
    def to_dict(self):
        return {"id": self.id, "campeonato_id": self.campeonato_id, "rodada_id": self.rodada_id,
                "equipe_casa_id": self.equipe_casa_id, "equipe_visitante_id": self.equipe_visitante_id,
                "equipe_casa": self.equipe_casa.nome if self.equipe_casa else None,
                "equipe_visitante": self.equipe_visitante.nome if self.equipe_visitante else None,
                "data_hora": self.data_hora.isoformat() if self.data_hora else None, "local": self.local,
                "placar_casa": self.placar_casa, "placar_visitante": self.placar_visitante,
                "status": self.status}


class Classificacao(db.Model):
    __tablename__ = "classificacoes"
    __table_args__ = (db.UniqueConstraint("campeonato_id", "equipe_id", name="uq_classificacao_campeonato_equipe"),)
    id = db.Column(db.Integer, primary_key=True)
    campeonato_id = db.Column(db.Integer, db.ForeignKey("campeonatos.id"), nullable=False)
    equipe_id = db.Column(db.Integer, db.ForeignKey("equipes.id"), nullable=False)
    jogos = db.Column(db.Integer, default=0, nullable=False)
    vitorias = db.Column(db.Integer, default=0, nullable=False)
    empates = db.Column(db.Integer, default=0, nullable=False)
    derrotas = db.Column(db.Integer, default=0, nullable=False)
    pontos_pro = db.Column(db.Integer, default=0, nullable=False)
    pontos_contra = db.Column(db.Integer, default=0, nullable=False)
    saldo = db.Column(db.Integer, default=0, nullable=False)
    pontos = db.Column(db.Integer, default=0, nullable=False)
    atualizado_em = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    campeonato = db.relationship("Campeonato", back_populates="classificacoes")
    equipe = db.relationship("Equipe")
    def to_dict(self):
        return {"equipe_id": self.equipe_id, "equipe": self.equipe.nome if self.equipe else None,
                "jogos": self.jogos, "vitorias": self.vitorias, "empates": self.empates,
                "derrotas": self.derrotas, "pontos_pro": self.pontos_pro,
                "pontos_contra": self.pontos_contra, "saldo": self.saldo, "pontos": self.pontos}


class Estatistica(db.Model):
    __tablename__ = "estatisticas"
    id = db.Column(db.Integer, primary_key=True)
    campeonato_id = db.Column(db.Integer, db.ForeignKey("campeonatos.id"), nullable=False)
    equipe_id = db.Column(db.Integer, db.ForeignKey("equipes.id"))
    atleta_id = db.Column(db.Integer, db.ForeignKey("atletas.id"))
    tipo = db.Column(db.String(40), nullable=False)
    quantidade = db.Column(db.Integer, default=0, nullable=False)
    atualizado_em = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    campeonato = db.relationship("Campeonato", back_populates="estatisticas")
    equipe = db.relationship("Equipe")
    atleta = db.relationship("Atleta")
    def to_dict(self):
        return {"id": self.id, "campeonato_id": self.campeonato_id, "equipe_id": self.equipe_id,
                "atleta_id": self.atleta_id, "tipo": self.tipo, "quantidade": self.quantidade}
