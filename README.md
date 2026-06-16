# Task Manager API

API REST para gerenciamento de tarefas construida com **Python + FastAPI + PostgreSQL**,
utilizando o padrao Repository para separacao de responsabilidades.

## Tecnologias

- Python 3.11+
- FastAPI
- PostgreSQL + Psycopg2
- Pydantic v2

## Como rodar

```bash
# 1. Configurar banco
cp .env.example .env
# edite .env com suas credenciais

# 2. Rodar a migration
psql $DATABASE_URL -f migrations/001_create_tasks.sql

# 3. Instalar e subir
pip install -r requirements.txt
uvicorn main:app --reload
```

Documentacao: `http://localhost:8000/docs`

## Endpoints

| Metodo | Rota | Descricao |
|--------|------|-----------|
| GET | `/tasks` | Listar todas as tarefas |
| GET | `/tasks/{id}` | Buscar por ID |
| POST | `/tasks` | Criar tarefa |
| PUT | `/tasks/{id}` | Atualizar tarefa |
| DELETE | `/tasks/{id}` | Deletar tarefa |

## Status possiveis: `pendente` · `em_andamento` · `concluida`
