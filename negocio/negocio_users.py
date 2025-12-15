from modelos.modelos import UserModel
from datos import insertar_datos, obtener_datos
import hashlib

def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()

def registrar_usuario(user: UserModel):
    user.password = hash_password(user.password)
    insertar_datos.insertar_usuario(user)

def login_usuario(username: str, password: str):
    password_hash = hash_password(password)
    user = obtener_datos.obtener_usuario(username)
    if user and user.password == password_hash:
        return user
    return None