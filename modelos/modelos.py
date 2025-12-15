from pydantic import BaseModel
from typing import Optional

class UserModel(BaseModel):
    id: Optional[int]
    name: str
    username: str
    email: str
    password: Optional[str]  
    role: Optional[str] = "user"
    created_at: Optional[str]

class TodoModel(BaseModel):
    id: Optional[int]
    userId: int
    title: str
    completed: Optional[bool] = False

class EconomicIndicatorModel(BaseModel):
    id: Optional[int]
    indicator_name: str
    value_date: str
    value: float
    consulta_date: str
    usuario_id: int
    fuente: str
