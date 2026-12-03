# Referência da API

Todas as respostas são JSON. Rotas protegidas usam `Authorization: Bearer <access_token>`.

| Método | Rota | Acesso | Finalidade |
|---|---|---|---|
| GET | `/api/health` | Público | Saúde da API |
| POST | `/api/auth/register` | Público | Criar organizador |
| POST | `/api/auth/login` | Público | Autenticar |
| GET | `/api/auth/me` | JWT | Consultar usuário |
| GET | `/api/modalidades` | Público | Listar modalidades |
| POST | `/api/modalidades` | Admin | Criar modalidade |
| GET | `/api/campeonatos` | Público | Campeonatos publicados |
| GET | `/api/admin/campeonatos` | JWT | Campeonatos do organizador |
| POST | `/api/campeonatos` | JWT | Criar campeonato |
| GET/PUT/DELETE | `/api/campeonatos/{id}` | Público/JWT | Consultar, editar e excluir |
| GET/POST | `/api/equipes` | Público/JWT | Listar e cadastrar equipes |
| PUT/DELETE | `/api/equipes/{id}` | JWT | Editar e excluir equipe |
| GET/POST | `/api/equipes/{id}/atletas` | Público/JWT | Listar e cadastrar atletas |
| GET | `/api/atletas` | Público | Listar atletas |
| PUT/DELETE | `/api/atletas/{id}` | JWT | Editar e excluir atleta |
| GET/POST | `/api/campeonatos/{id}/inscricoes` | Público/JWT | Consultar e inscrever equipes |
| DELETE | `/api/campeonatos/{id}/inscricoes/{inscricao}` | JWT | Cancelar inscrição |
| GET/POST | `/api/campeonatos/{id}/rodadas` | Público/JWT | Consultar e criar rodadas |
| GET/POST | `/api/campeonatos/{id}/partidas` | Público/JWT | Consultar e agendar partidas |
| PATCH | `/api/partidas/{id}/resultado` | JWT | Registrar resultado |
| PATCH | `/api/partidas/{id}/agendar` | JWT | Reagendar partida |
| DELETE | `/api/partidas/{id}` | JWT | Excluir partida |
| GET | `/api/campeonatos/{id}/classificacao` | Público | Consultar classificação |
| GET/POST | `/api/campeonatos/{id}/estatisticas` | Público/JWT | Consultar e registrar estatística |
| GET | `/api/dashboard` | JWT | Indicadores do organizador |

Observação: as permissões devem ser testadas no ambiente publicado antes de abrir a aplicação ao público.
