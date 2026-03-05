import sqlite3
from datetime import datetime # Para saber qué día es hoy
from dateutil.relativedelta import relativedelta # Para sumar meses fácilmente

def registrar_nuevo_alumno(dni, nombre, meses_abonados):
    # 1. Conexión: Entramos a la base de datos
    conexion = sqlite3.connect('gimnasio.db')
    cursor = conexion.cursor()

    # 2. Lógica de Negocio: Calculamos la fecha de vencimiento
    # Tomamos la fecha actual (hoy)
    fecha_hoy = datetime.now()
    # Le sumamos la cantidad de meses que el socio pagó (ej: 1, 3 o 12 meses)
    fecha_vencimiento = fecha_hoy + relativedelta(months=meses_abonados)
    
    # 3. Formateo: Convertimos la fecha a un texto que SQLite entienda (YYYY-MM-DD)
    # Ejemplo: '2024-05-20'
    vencimiento_str = fecha_vencimiento.strftime('%Y-%m-%d')

    try:
        # 4. Guardado: Insertamos los datos en la tabla 'alumnos'
        # Nota: Aquí usamos la columna 'vencimiento' que creamos para el control de acceso
        cursor.execute('''
            INSERT INTO alumnos (dni, nombre, vencimiento) 
            VALUES (?, ?, ?)
        ''', (dni, nombre, vencimiento_str))
        
        conexion.commit() # Guardamos los cambios en el archivo .db
        print(f"✅ Alumno {nombre} registrado con éxito.")
        print(f"📅 Su acceso vence el: {vencimiento_str}")

    except sqlite3.IntegrityError:
        # 5. Seguridad: Si el DNI ya existe, el sistema rebota la carga para no duplicar socios
        print(f"❌ Error: El DNI {dni} ya está registrado.")
    finally:
        # 6. Cierre: Siempre cerramos para no dejar la DB ocupada
        conexion.close()

# Bloque de ejecución manual
if __name__ == "__main__":
    # Ejemplo: Registramos a Messi con 3 meses de suscripción (Paga hoy, vence en 90 días)
    registrar_nuevo_alumno("102030", "Lionel Messi", 3)