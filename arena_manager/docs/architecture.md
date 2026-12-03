# Arquitetura

A aplicação separa frontend e backend e os integra por API REST JSON.

## Backend
Python + Flask + SQLAlchemy + PostgreSQL. A organização segue três camadas:
- `app/models`: entidades, colunas, chaves e relacionamentos.
- `app/services`: regras de negócio e operações, incluindo cálculo da classificação.
- `app/routes`: endpoints HTTP, autenticação, validação e respostas JSON.

## Frontend
Next.js, React, TypeScript e Tailwind CSS. A interface possui visão geral, listagem de campeonatos, detalhes com classificação e partidas, e listagem de equipes.

## Segurança
JWT protege operações administrativas. Senhas são armazenadas com hash. Segredos e URLs de banco devem ser variáveis de ambiente. CORS deve permitir somente o domínio do frontend publicado.

## Persistência
PostgreSQL em produção. Para execução inicial sem configurar PostgreSQL, a configuração local padrão usa SQLite. A URL de conexão é definida em `DATABASE_URL`.

## Publicação
Frontend: projeto Next.js na Vercel. Backend: adaptador Python para Vercel incluído, sujeito a teste real de compatibilidade e configuração. Alternativamente, API em serviço de hospedagem Python e frontend na Vercel. A aplicação só deve ser considerada entregue após validar URL pública, conexão com banco e operações principais.
