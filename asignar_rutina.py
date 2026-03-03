import sqlite3

def asignar_ejercicio(dni, ejercicio, dia, series, reps, peso):
    conexion = sqlite3.connect('gimnasio.db')
    cursor = conexion.cursor()

    try:
        # Usamos los nombres de columnas que tienes en tu CREATE TABLE
        cursor.execute('''
            INSERT INTO rutinas (dni_alumno, nombre_ejercicio, dia, series, repeticiones, peso)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (dni, ejercicio, dia, series, reps, peso))
        
        conexion.commit()
        print(f"✅ Ejercicio '{ejercicio}' asignado a DNI {dni} para el {dia}.")

    except sqlite3.Error as e:
        print(f"❌ Error al asignar rutina: {e}")
    finally:
        conexion.close()

if __name__ == "__main__":
    # Probamos con Messi (DNI 102030)
    # Como tu tabla pide "nombre_ejercicio", le pasamos el texto directamente
    asignar_ejercicio("102030", "Sentadillas", "Día 1", "4", "10", "60kg")