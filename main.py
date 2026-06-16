from fastapi import FastAPI
from routes.tasks import router as tasks_router

app = FastAPI(
    title="Task Manager API",
    description="API REST para gerenciamento de tarefas com PostgreSQL e padrao Repository.",
    version="1.0.0",
)

app.include_router(tasks_router, prefix="/tasks", tags=["Tasks"])

@app.get("/", tags=["Health"])
def health():
    return {"status": "ok"}
