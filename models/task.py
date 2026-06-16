from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from enum import Enum

class StatusEnum(str, Enum):
    pendente = "pendente"
    em_andamento = "em_andamento"
    concluida = "concluida"

class TaskCreate(BaseModel):
    titulo: str
    descricao: Optional[str] = None
    status: StatusEnum = StatusEnum.pendente

class TaskUpdate(BaseModel):
    titulo: Optional[str] = None
    descricao: Optional[str] = None
    status: Optional[StatusEnum] = None

class Task(BaseModel):
    id: int
    titulo: str
    descricao: Optional[str]
    status: StatusEnum
    criada_em: datetime
    atualizada_em: datetime