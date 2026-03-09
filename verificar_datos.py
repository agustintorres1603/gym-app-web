import sqlite3

def check():
    conexion = sqlite3.connect('gimnasio.db')
    cursor = conexion.cursor()
    
    # 1. Ver si la tabla existe y qué tiene
    try:
        cursor.execute('SELECT * FROM ejercicios')
        filas = cursor.fetchall()
        
        if not filas:
            print("⚠️ La tabla 'ejercicios' existe pero está VACÍA.")
        else:
            print(f"✅ Se encontraron {len(filas)} ejercicios:")
            for f in filas:
                print(f"   - ID: {f[0]} | Nombre: {f[1]} | Músculo: {f[2]}")
                
    except sqlite3.OperationalError as e:
        print(f"❌ Error: La tabla no existe o la DB está mal creada. {e}")
        
    conexion.close()

if __name__ == "__main__":
    check()