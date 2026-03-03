import sqlite3
from datetime import datetime
from dateutil.relativedelta import relativedelta

def registrar_nuevo_alumno(dni, nombre, meses_abonados):
    # Conectamos con la base de datos que ya creamos antes
    conexion = sqlite3.connect('gimnasio.db')
    cursor = conexion.cursor()

    # Calculamos la fecha de vencimiento: Hoy + los meses que pagó
    fecha_hoy = datetime.now()
    fecha_vencimiento = fecha_hoy + relativedelta(months=meses_abonados)
    
    # Lo pasamos a formato de texto (Año-Mes-Día) para la base de datos
    vencimiento_str = fecha_vencimiento.strftime('%Y-%m-%d')

    try:
        # Metemos los datos en la tabla 'alumnos'
        cursor.execute('''
            INSERT INTO alumnos (dni, nombre, vencimiento) 
            VALUES (?, ?, ?)
        ''', (dni, nombre, vencimiento_str))
        
        conexion.commit() # ¡IMPORTANTE! Esto guarda los cambios
        print(f"✅ Alumno {nombre} registrado con éxito.")
        print(f"📅 Su acceso vence el: {vencimiento_str}")

    except sqlite3.IntegrityError:
        print(f"❌ Error: El DNI {dni} ya está registrado.")
    finally:
        conexion.close()

# Aquí es donde le damos la orden de ejecutarse
if __name__ == "__main__":
    # Vamos a registrar a Messi con el DNI 102030 y 3 meses de suscripción
    registrar_nuevo_alumno("102030", "Lionel Messi", 3)