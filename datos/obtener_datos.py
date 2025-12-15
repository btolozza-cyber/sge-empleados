from datos.conexion import get_connection
from modelos.modelos import UserModel, TodoModel, EconomicIndicatorModel

def obtener_usuarios() -> list[UserModel]:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, username, email, password_hash, role, created_at FROM users")
    resultados = cursor.fetchall()
    conn.close()
    return [
        UserModel(
            id=row[0],
            name=row[1],
            username=row[2],
            email=row[3],
            password=row[4],
            role=row[5],
            created_at=row[6]
        )
        for row in resultados
    ]

def obtener_usuario(username: str) -> UserModel | None:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, name, username, email, password_hash, role, created_at 
        FROM users 
        WHERE username = ?
    """, (username,))
    row = cursor.fetchone()
    conn.close()

    if row:
        return UserModel(
            id=row[0],
            name=row[1],
            username=row[2],
            email=row[3],
            password=row[4],
            role=row[5],
            created_at=row[6]
        )
    return None

def obtener_todos() -> list[TodoModel]:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, userId, title, completed FROM todos")
    resultados = cursor.fetchall()
    conn.close()
    return [
        TodoModel(
            id=row[0],
            userId=row[1],
            title=row[2],
            completed=bool(row[3])
        )
        for row in resultados
    ]

def obtener_indicadores() -> list[EconomicIndicatorModel]:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, indicator_name, value_date, value, consulta_date, usuario_id, fuente FROM economic_indicators")
    resultados = cursor.fetchall()
    conn.close()
    return [
        EconomicIndicatorModel(
            id=row[0],
            indicator_name=row[1],
            value_date=row[2],
            value=row[3],
            consulta_date=row[4],
            usuario_id=row[5],
            fuente=row[6]
        )
        for row in resultados
    ]