import sqlite3

def crear_base_de_datos():
    # 1. Conexión: Crea el archivo físico de la base de datos
    conexion = sqlite3.connect('gimnasio.db')
    cursor = conexion.cursor()

    # 2. Tabla de ALUMNOS (Control de acceso y fecha de vencimiento)
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS alumnos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        dni TEXT UNIQUE NOT NULL,
        edad INTEGER,
        password TEXT NOT NULL  -- <-- NUEVA COLUMNA
    )
''')

    # 3. Tabla de EJERCICIOS (El catálogo para que el profesor elija)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS ejercicios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            musculo TEXT NOT NULL
        )
    ''')

    # 4. Tabla de RUTINAS (La unión: Alumno + Ejercicio + Día)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS rutinas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            dni_alumno TEXT,
            nombre_ejercicio TEXT, -- Guardamos el nombre directo para facilitar
            dia TEXT NOT NULL,      -- Ejemplo: "Día 1", "Día 2"
            series TEXT,
            repeticiones TEXT,
            peso TEXT,
            FOREIGN KEY (dni_alumno) REFERENCES alumnos (dni)
        )
    ''')

    conexion.commit()
    conexion.close()
    print("✅ ¡Estructura de base de datos creada con éxito!")

if __name__ == "__main__":
    crear_base_de_datos()