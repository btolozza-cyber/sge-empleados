-- Tabla usuarios 
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    username TEXT UNIQUE NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    role TEXT DEFAULT 'user',
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);

-- Tabla de tareas (TODOS) 
CREATE TABLE IF NOT EXISTS todos (
    id INTEGER PRIMARY KEY,
    userId INTEGER NOT NULL,
    title TEXT NOT NULL,
    completed BOOLEAN NOT NULL,
    FOREIGN KEY (userId) REFERENCES users(id)
);

-- Tabla para registrar indicadores económicos
CREATE TABLE IF NOT EXISTS economic_indicators (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    indicator_name TEXT NOT NULL,
    value_date TEXT NOT NULL,
    value REAL NOT NULL,
    consulta_date TEXT NOT NULL,
    usuario_id INTEGER,
    fuente TEXT NOT NULL,
    FOREIGN KEY (usuario_id) REFERENCES users(id)
);
