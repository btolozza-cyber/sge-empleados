from auxiliares import validaciones, apidata
from datos import insertar_datos, obtener_datos
from modelos.modelos import UserModel, TodoModel, EconomicIndicatorModel
import hashlib


def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


def menu_principal():
    while True:
        print("\n--- Sistema de Gestión de Empleados ---")
        print("1. Registrar usuario")
        print("2. Iniciar sesión")
        print("3. Consultar API y guardar datos")
        print("4. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_usuario()
        elif opcion == "2":
            login_usuario()
        elif opcion == "3":
            consultar_guardar_api()
        elif opcion == "4":
            print("Saliendo...")
            break
        else:
            print("Opción inválida. Intente nuevamente.")

def registrar_usuario():
    print("\n--- Registro de Usuario ---")
    name = input("Nombre: ")
    username = input("Usuario: ")
    email = input("Email: ")
    password = input("Contraseña: ")

    if not validaciones.validar_email(email):
        print("Email inválido.")
        return

    if not validaciones.validar_password(password):
        print("Contraseña inválida. Debe tener al menos 6 caracteres.")
        return

    password_hash = hash_password(password)

    user = UserModel(
        id=None,
        name=name,
        username=username,
        email=email,
        password=password_hash,
        role="user", 
        created_at=None  
    )
    insertar_datos.insertar_usuario(user)
    print("Usuario registrado correctamente.")

def login_usuario():
    print("\n--- Login ---")
    username = input("Usuario: ")
    password = input("Contraseña: ")
    password_hash = hash_password(password)

    user = obtener_datos.obtener_usuario(username)

    if user and user.password == password_hash:
        print(f"Bienvenido, {user.name}!")
    else:
        print("Usuario o contraseña incorrecta.")

def consultar_guardar_api():
    print("\n--- Consulta de API ---")

    datos = apidata.obtener_datos_api("https://jsonplaceholder.typicode.com/todos")
    print("Datos obtenidos:", datos)

    for item in datos:
        indicador = EconomicIndicatorModel(
            id=item.get("id"),
            indicator_name=item.get("name", item.get("title", "Sin nombre")),
            value_date=item.get("date", "2025-01-01"),
            value=item.get("value", 0),
            consulta_date=item.get("consulta_date", "2025-01-01"),
            usuario_id=item.get("usuario_id", 1),
            fuente=item.get("fuente", "API o Dummy")
        )
        insertar_datos.insertar_indicador(indicador)
    print("Datos guardados en la base de datos.")

if __name__ == "__main__":
    menu_principal()
