from fastapi import APIRouter
from models.task import Task, TaskCreate, TaskUpdate
from repositories.task_repository import TaskRepository
from typing import List

router = APIRouter()
repo = TaskRepository()

@router.get("/", response_model=List[Task])
def listar():
    return repo.listar()

@router.get("/{task_id}", response_model=Task)
def buscar(task_id: int):
    return repo.buscar_por_id(task_id)

@router.post("/", response_model=Task, status_code=201)
def criar(data: TaskCreate):
    return repo.criar(data)

@router.put("/{task_id}", response_model=Task)
def atualizar(task_id: int, data: TaskUpdate):
    return repo.atualizar(task_id, data)

@router.delete("/{task_id}")
def deletar(task_id: int):
    return repo.deletar(task_id)