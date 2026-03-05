import sqlite3

def cargar_catalogo():
    # 1. Conexión: Abrimos el archivo de la base de datos para escribir en él
    conexion = sqlite3.connect('gimnasio.db')
    cursor = conexion.cursor()

    # 2. El Catálogo: Esta es una lista de 'tuplas' (parejas de datos)
    # Aquí es donde agregas o quitas los ejercicios que ofrece el gimnasio
    lista_ejercicios = [
        ('Press de Banca', 'Pecho'),
        ('Sentadilla libre', 'Piernas'),
        ('Remo con barra', 'Espalda'),
        ('Press Militar', 'Hombros'),
        ('Curl de Bíceps', 'Brazos')
    ]

    # 3. Inserción Masiva: 'executemany' es un superpoder de Python.
    # En lugar de hacer 5 inserts por separado, mete toda la lista de un solo golpe.
    # Los '?' son los huecos donde se meterán 'Nombre' y 'Musculo' automáticamente.
    cursor.executemany('INSERT INTO ejercicios (nombre, musculo) VALUES (?, ?)', lista_ejercicios)

    # 4. Guardar: Sin el commit, los ejercicios se 'olvidan' al cerrar el programa
    conexion.commit()
    
    # 5. Limpieza: Cerramos la conexión para liberar el archivo .db
    conexion.close()
    print("✅ Catálogo de ejercicios cargado con éxito.")

# El bloque de ejecución: solo corre si ejecutas este archivo directamente
if __name__ == "__main__":
    cargar_catalogo()