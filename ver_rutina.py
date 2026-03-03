import sqlite3

def consultar_rutina(dni_usuario):
    conexion = sqlite3.connect('gimnasio.db')
    cursor = conexion.cursor()

    # Buscamos en la tabla rutinas todo lo que coincida con ese DNI
    cursor.execute('''
        SELECT nombre_ejercicio, dia, series, repeticiones, peso 
        FROM rutinas 
        WHERE dni_alumno = ?
    ''', (dni_usuario,))

    rutinas = cursor.fetchall()

    if rutinas:
        print(f"\n--- RUTINA PARA EL DNI: {dni_usuario} ---")
        for r in rutinas:
            print(f"🔹 {r[1]} | {r[0]}: {r[2]} series x {r[3]} reps ({r[4]})")
        print("------------------------------------------\n")
    else:
        print(f"⚠️ No se encontró ninguna rutina para el DNI {dni_usuario}.")

    conexion.close()

if __name__ == "__main__":
    # Aquí pedimos el DNI por teclado para que sea interactivo
    dni_input = input("Ingrese el DNI del socio para ver su rutina: ")
    consultar_rutina(dni_input)