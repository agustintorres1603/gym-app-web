import sqlite3

def cargar_catalogo():
    conexion = sqlite3.connect('gimnasio.db')
    cursor = conexion.cursor()

    # Lista de ejercicios para cargar (Nombre, Musculo)
    lista_ejercicios = [
        ('Press de Banca', 'Pecho'),
        ('Sentadilla libre', 'Piernas'),
        ('Remo con barra', 'Espalda'),
        ('Press Militar', 'Hombros'),
        ('Curl de Bíceps', 'Brazos')
    ]

    # La orden SQL 'INSERT' sirve para meter datos
    # Usamos '?' para que sea más seguro
    cursor.executemany('INSERT INTO ejercicios (nombre, musculo) VALUES (?, ?)', lista_ejercicios)

    conexion.commit()
    conexion.close()
    print("✅ Catálogo de ejercicios cargado con éxito.")

if __name__ == "__main__":
    cargar_catalogo()