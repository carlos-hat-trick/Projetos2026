# Arena Manager — AV6

Sistema web para gerenciamento de campeonatos esportivos. Projeto full-stack com dez classes de domínio, API Flask e interface Next.js.

## Funcionalidades implementadas

- Autenticação por JWT e cadastro de organizadores.
- Cadastro e consulta de modalidades.
- Cadastro e consulta de campeonatos.
- Cadastro de equipes e atletas.
- Inscrição de equipes em campeonatos.
- Criação de rodadas e partidas.
- Registro de resultados com validações.
- Cálculo automático de classificação.
- Consulta de estatísticas.
- Script de dados demonstrativos.

## Tecnologias

- Python 3.11+
- Flask, Flask-SQLAlchemy, Flask-Migrate, Flask-JWT-Extended
- PostgreSQL
- Next.js, React, TypeScript e Tailwind CSS

## Estrutura

```text
arena-manager/
├── backend/
│   ├── app/models/       # Models
│   ├── app/services/     # Regras de negócio
│   ├── app/routes/       # API REST
│   ├── api/              # Entrada para Vercel
│   ├── run.py
│   └── seed.py
├── frontend/
│   ├── app/
│   ├── components/
│   └── lib/
├── docs/
└── screenshots/
```

## Executar localmente

### 1. Banco de dados

Crie um banco PostgreSQL chamado `arena_manager`.

### 2. Backend

No terminal:

```bash
cd backend
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
Copy-Item .env.example .env
pip install -r requirements.txt
```

Edite `backend/.env` e informe uma `DATABASE_URL` válida. Para desenvolvimento sem PostgreSQL, a configuração padrão utiliza SQLite.

Crie as tabelas e os dados demonstrativos:

```bash
python seed.py
```

Inicie a API:

```bash
python run.py
```

API: `http://localhost:5000/api/health`

### 3. Frontend

Em outro terminal:

```bash
cd frontend
npm install
```

Windows PowerShell:

```powershell
Copy-Item .env.example .env.local
```

Inicie:

```bash
npm run dev
```

Acesse `http://localhost:3000`.

## Acesso demonstrativo

Depois de executar `python seed.py`:

- E-mail: `admin@arenamanager.dev`
- Senha: `ArenaDemo2026!`

**Importante:** credenciais exclusivamente demonstrativas. Troque-as antes de qualquer publicação real. O seed não cria novamente o administrador se ele já existir.

## Rotas principais

| Método | Endpoint | Descrição |
|---|---|---|
| POST | `/api/auth/register` | Cadastro de organizador |
| POST | `/api/auth/login` | Login |
| GET | `/api/auth/me` | Usuário autenticado |
| GET/POST | `/api/campeonatos` | Listar/criar campeonatos |
| GET/PUT | `/api/campeonatos/{id}` | Consultar/editar campeonato |
| GET/POST | `/api/equipes` | Listar/criar equipes |
| GET/POST | `/api/equipes/{id}/atletas` | Listar/criar atletas |
| GET/POST | `/api/campeonatos/{id}/inscricoes` | Listar/criar inscrições |
| POST | `/api/campeonatos/{id}/rodadas` | Criar rodada |
| GET/POST | `/api/campeonatos/{id}/partidas` | Listar/criar partidas |
| PATCH | `/api/partidas/{id}/resultado` | Registrar resultado |
| GET | `/api/campeonatos/{id}/classificacao` | Consultar classificação |
| GET | `/api/campeonatos/{id}/estatisticas` | Consultar estatísticas |

Rotas protegidas exigem `Authorization: Bearer <token>`.

## Arquitetura

- **Models:** entidades e relacionamentos SQLAlchemy.
- **Services:** regras de negócio, incluindo recálculo da classificação.
- **Routes:** endpoints HTTP e validação de entrada.

Veja `docs/miniworld.md`, `docs/entities.md`, `docs/architecture.md`, `docs/api.md` e `docs/deploy.md`.

## Deploy

O frontend pode ser publicado como projeto Next.js na Vercel. A API possui um adaptador inicial em `backend/api/index.py` e `backend/vercel.json`, mas o deploy Flask/Python deve ser validado na conta e no ambiente de produção. Configure `DATABASE_URL`, `SECRET_KEY`, `JWT_SECRET_KEY`, `FRONTEND_ORIGIN` e `NEXT_PUBLIC_API_URL` como variáveis de ambiente. Não envie `.env` ao GitHub.

Para reduzir riscos de incompatibilidade, se o runtime Python da Vercel não atender às dependências da API, hospede o backend em um serviço Python compatível e mantenha o frontend na Vercel.

## Evidências da execução

Adicione em `screenshots/` capturas reais da aplicação rodando localmente. Não use imagens conceituais como se fossem prints de execução.

## Equipe

Preencha os nomes e a contribuição real de cada integrante antes de entregar.

## URLs de entrega

- Repositório GitHub: https://github.com/carlos-hat-trick/Projetos2026/tree/main/arena_manager
- Aplicação hospedada: https://frontend-woad-delta-20.vercel.app
- API hospedada: https://backend-five-psi-11.vercel.app/api


## Área administrativa

Acesse `http://localhost:3000/admin` para entrar como organizador e utilizar os formulários de:
- criação de campeonatos e equipes;
- cadastro de atletas;
- inscrição de equipes;
- criação de rodadas e agendamento de partidas;
- lançamento de placares com recálculo automático da classificação.

## Publicação com variáveis de ambiente

### Backend
- `DATABASE_URL`: URL PostgreSQL.
- `SECRET_KEY`: segredo Flask aleatório.
- `JWT_SECRET_KEY`: segredo JWT aleatório.
- `FRONTEND_ORIGIN`: domínio público do frontend.

### Frontend
- `NEXT_PUBLIC_API_URL`: URL pública da API terminando em `/api`.

O backend tem configuração inicial para Vercel Python e alternativa Gunicorn/Procfile. O deploy precisa ser validado com o banco de produção e com as configurações reais da conta. Não existe forma segura de criar repositório GitHub, provisionar banco ou publicar em contas externas sem autorização e credenciais do proprietário.

## Contribuições da equipe

| Integrante | Atuação real no projeto |
|---|---|
| Preencher com o nome | Modelagem e documentação |
| Preencher com o nome | Backend e banco de dados |
| Preencher com o nome | Frontend e experiência do usuário |
| Preencher com o nome | Testes, dados e publicação |

A tabela deve ser ajustada para refletir o trabalho efetivamente realizado por cada integrante.
