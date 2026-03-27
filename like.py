import sqlite3  # Base de datos

# Conectar base de datos
conn = sqlite3.connect("recetas.db")
cursor = conn.cursor()

# ===== TABLAS =====

# Usuarios
cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT UNIQUE
)
""")

# Recetas
cursor.execute("""
CREATE TABLE IF NOT EXISTS recetas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT
)
""")

# Likes
cursor.execute("""
CREATE TABLE IF NOT EXISTS likes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    usuario_id INTEGER,
    receta_id INTEGER,
    UNIQUE(usuario_id, receta_id)
)
""")

conn.commit()

# ===== FUNCIONES =====

# Agregar usuario
def agregar_usuario(nombre):
    try:
        cursor.execute("INSERT INTO usuarios (nombre) VALUES (?)", (nombre,))
        conn.commit()
    except sqlite3.IntegrityError:
        print("Usuario ya existe")

# Agregar receta
def agregar_receta(nombre):
    cursor.execute("INSERT INTO recetas (nombre) VALUES (?)", (nombre,))
    conn.commit()

# Dar like
def dar_like(usuario, receta_id):
    cursor.execute("SELECT id FROM usuarios WHERE nombre=?", (usuario,))
    u = cursor.fetchone()

    if u:
        try:
            cursor.execute(
                "INSERT INTO likes (usuario_id, receta_id) VALUES (?, ?)",
                (u[0], receta_id)
            )
            conn.commit()
            print("Like añadido")
        except sqlite3.IntegrityError:
            print("Ya dio like")
    else:
        print("Usuario no existe")

# Quitar like
def quitar_like(usuario, receta_id):
    cursor.execute("SELECT id FROM usuarios WHERE nombre=?", (usuario,))
    u = cursor.fetchone()

    if u:
        cursor.execute(
            "DELETE FROM likes WHERE usuario_id=? AND receta_id=?",
            (u[0], receta_id)
        )
        conn.commit()
        print("Like eliminado")
    else:
        print("Usuario no existe")

# Contar likes
def contar_likes(receta_id):
    cursor.execute("SELECT COUNT(*) FROM likes WHERE receta_id=?", (receta_id,))
    print("Likes:", cursor.fetchone()[0])


# ===== PRUEBA =====

agregar_usuario("Juan")
agregar_receta("Arroz con pollo")

dar_like("Juan ", 1)
contar_likes(1)

quitar_like("Juan", 1)
contar_likes(1)

# Cerrar base de datos
conn.close()