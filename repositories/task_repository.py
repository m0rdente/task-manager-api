from database import get_connection
from models.task import TaskCreate, TaskUpdate
from fastapi import HTTPException

class TaskRepository:
    def listar(self):
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT * FROM tasks ORDER BY criada_em DESC")
                return cur.fetchall()

    def buscar_por_id(self, task_id: int):
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT * FROM tasks WHERE id = %s", (task_id,))
                task = cur.fetchone()
                if not task:
                    raise HTTPException(status_code=404, detail="Tarefa nao encontrada.")
                return task

    def criar(self, data: TaskCreate):
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "INSERT INTO tasks (titulo, descricao, status) VALUES (%s, %s, %s) RETURNING *",
                    (data.titulo, data.descricao, data.status.value),
                )
                conn.commit()
                return cur.fetchone()

    def atualizar(self, task_id: int, data: TaskUpdate):
        self.buscar_por_id(task_id)
        campos = {k: v for k, v in data.model_dump().items() if v is not None}
        if not campos:
            raise HTTPException(status_code=400, detail="Nenhum campo para atualizar.")
        sets = ", ".join(f"{k} = %s" for k in campos)
        valores = list(campos.values()) + [task_id]
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    f"UPDATE tasks SET {sets}, atualizada_em = NOW() WHERE id = %s RETURNING *",
                    valores,
                )
                conn.commit()
                return cur.fetchone()

    def deletar(self, task_id: int):
        self.buscar_por_id(task_id)
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("DELETE FROM tasks WHERE id = %s", (task_id,))
                conn.commit()
        return {"message": "Tarefa removida com sucesso."}