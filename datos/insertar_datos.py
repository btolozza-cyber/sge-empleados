from datos.conexion import get_connection
from modelos.modelos import EconomicIndicatorModel

def insertar_usuario(user: UserModel):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO users (name, username, email, password_hash, role)
        VALUES (?, ?, ?, ?, ?)
    """, (
        user.name,
        user.username,
        user.email,
        user.password,  
        user.role
    ))
    conn.commit()
    conn.close()

def insertar_todo(userId, title, completed=False):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO todos (userId, title, completed)
        VALUES (?, ?, ?)
    """, (userId, title, completed))
    conn.commit()
    conn.close()

def insertar_indicador(indicador: EconomicIndicatorModel):
    """
    Inserta un objeto EconomicIndicatorModel en la tabla economic_indicators.
    """
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO economic_indicators 
        (indicator_name, value_date, value, consulta_date, usuario_id, fuente)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        indicador.indicator_name,
        indicador.value_date,
        indicador.value,
        indicador.consulta_date,
        indicador.usuario_id,
        indicador.fuente
    ))
    conn.commit()
    conn.close()
