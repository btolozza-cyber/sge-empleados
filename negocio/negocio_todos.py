from modelos.modelos import TodoModel
from datos import insertar_datos, obtener_datos

def crear_todo(todo: TodoModel):
    insertar_datos.insertar_todo(todo)

def listar_todos(usuario_id: int):
    return obtener_datos.obtener_todos_usuario(usuario_id)
