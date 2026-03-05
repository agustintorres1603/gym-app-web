import sqlite3

# Definimos la función que hace el trabajo sucio de insertar datos
def asignar_ejercicio(dni, ejercicio, dia, series, reps, peso):
    # 1. Abrimos la conexión con el archivo de la base de datos
    conexion = sqlite3.connect('gimnasio.db')
    
    # 2. Creamos el cursor (el mensajero que lleva las órdenes SQL)
    cursor = conexion.cursor()

    try:
        # 3. Preparamos la orden INSERT. 
        # Usamos '?' para evitar que datos extraños rompan la base de datos (seguridad)
        cursor.execute('''
            INSERT INTO rutinas (dni_alumno, nombre_ejercicio, dia, series, repeticiones, peso)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (dni, ejercicio, dia, series, reps, peso))
        
        # 4. Confirmamos la operación. Sin el commit, los datos no se graban.
        conexion.commit()
        print(f"✅ Ejercicio '{ejercicio}' asignado a DNI {dni} para el {dia}.")

    except sqlite3.Error as e:
        # 5. Si algo sale mal (ej: la tabla no existe), atrapamos el error aquí
        print(f"❌ Error al asignar rutina: {e}")
    finally:
        # 6. Cerramos la conexión siempre, para no dejar el archivo "trabado"
        conexion.close()

# Esta parte solo se ejecuta si le das 'Play' directamente a ESTE archivo
if __name__ == "__main__":
    # Prueba manual para cargar un dato rápido sin abrir el navegador
    # dni, ejercicio, dia, series, repeticiones, peso
    asignar_ejercicio("102030", "Sentadillas", "Día 1", "4", "10", "60kg")