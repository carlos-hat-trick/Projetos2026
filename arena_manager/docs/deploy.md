# Publicação

## Banco PostgreSQL
Crie uma instância PostgreSQL gerenciada e copie a URL de conexão. Configure `DATABASE_URL` no backend. Garanta que o banco aceite conexões da hospedagem.

## Backend
Opção recomendada para previsibilidade: hospedagem compatível com Python + Gunicorn.
Comando de inicialização: `gunicorn run:app`.
Diretório de trabalho: `backend`.
Configure `SECRET_KEY`, `JWT_SECRET_KEY`, `DATABASE_URL` e `FRONTEND_ORIGIN`.
Execute `python seed.py` uma única vez para dados iniciais.

O adaptador `backend/api/index.py` e `backend/vercel.json` são incluídos para tentativa de deploy Python na Vercel, mas não se deve presumir compatibilidade de todas as dependências/runtime sem build e teste da implantação.

## Frontend na Vercel
Importe o repositório e selecione a pasta `frontend` como Root Directory.
Framework: Next.js.
Variável: `NEXT_PUBLIC_API_URL=https://SUA-API/api`.
Faça deploy e teste painel, listagem, login, criação, registro de placar e classificação.

## Segurança de produção
Troque credenciais de demonstração, não publique arquivos `.env`, use segredos fortes, configure CORS com o domínio exato e não use banco SQLite em ambiente serverless.
