def validar_email(email: str) -> bool:
    import re
    patron = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(patron, email) is not None

def validar_password(password: str) -> bool:
    return len(password) >= 6
