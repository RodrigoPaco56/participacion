import sqlite3

# Conexión a la base de datos
conn = sqlite3.connect('instituto.db')

# ====================== CREACIÓN DE TABLAS ======================
conn.execute('''
    CREATE TABLE IF NOT EXISTS cursos (
        id INTEGER PRIMARY KEY,
        descripcion TEXT NOT NULL,
        horas INTEGER NOT NULL
    )
''')

conn.execute('''
    CREATE TABLE IF NOT EXISTS estudiantes (
        id INTEGER PRIMARY KEY,
        nombre TEXT NOT NULL,
        apellido TEXT NOT NULL,
        fecha_nacimiento TEXT NOT NULL
    )
''')

conn.execute('''
    CREATE TABLE IF NOT EXISTS inscripciones (
        id INTEGER PRIMARY KEY,
        fecha_inscripcion TEXT NOT NULL,
        curso_id INTEGER NOT NULL,
        estudiante_id INTEGER NOT NULL,
        FOREIGN KEY (curso_id) REFERENCES cursos(id),
        FOREIGN KEY (estudiante_id) REFERENCES estudiantes(id)
    )
''')

# ====================== INSERTS DE PRUEBA ======================
conn.execute('''
    INSERT OR IGNORE INTO cursos (descripcion, horas) 
    VALUES ('JAVA PRINCIPIANTE', 20)
''')

conn.execute('''
    INSERT OR IGNORE INTO estudiantes (nombre, apellido, fecha_nacimiento) 
    VALUES ('IVAN', 'RODRIGO', '2000-01-01')
''')
conn.execute('''
    INSERT OR IGNORE INTO inscripciones (fecha_inscripcion, curso_id, estudiante_id) 
    VALUES ('2024-06-01', 1, 1)
''')
# Guardar los cambios
conn.commit()

# ====================== MOSTRAR DATOS ======================
print("\n=== CURSOS ===")
cursor = conn.execute('SELECT * FROM cursos')
for row in cursor:
    print(row)

print("\n=== ESTUDIANTES ===")
cursor = conn.execute('SELECT * FROM estudiantes')
for fila in cursor:
    print(fila)

print("\n=== INSCRIPCIONES ===")
cursor = conn.execute('SELECT * FROM inscripciones')
for fila in cursor:
    print(fila)

# Cerrar conexión (buena práctica)
conn.close()