from flask import Flask, render_template, request
import sqlite3

# Inicializamos la aplicación Flask
app = Flask(__name__)

# --- SECCIÓN: FUNCIONES DE AYUDA (Hablan con la base de datos) ---

def obtener_rutina_db(dni):
    """ Esta función busca en la DB qué ejercicios tiene asignados un DNI """
    conexion = sqlite3.connect('gimnasio.db')
    cursor = conexion.cursor()
    # Buscamos las columnas de la rutina filtrando por el DNI del alumno
    cursor.execute('''
        SELECT nombre_ejercicio, dia, series, repeticiones, peso 
        FROM rutinas WHERE dni_alumno = ?
    ''', (dni,))
    rutinas = cursor.fetchall() # Guardamos todos los resultados en una lista
    conexion.close()
    return rutinas # Entregamos la lista para que Flask la use

# --- SECCIÓN: RUTAS DEL ALUMNO (Lo que ven los socios) ---

@app.route('/')
def inicio():
    """ Es la página de entrada (la raíz). Por ahora solo muestra un texto """
    return "<h1>Bienvenido al Gym de Messi. Ve a /rutina/102030</h1>"

@app.route('/rutina/<dni>')
def ver_rutina(dni):
    """ Ruta dinámica: el <dni> que pongas en la URL entra aquí como variable """
    datos_rutina = obtener_rutina_db(dni) # Le pedimos a la DB los datos de ese DNI
    # 'render_template' toma el HTML y le 'inyecta' los datos de la DB
    return render_template('rutina.html', dni=dni, ejercicios=datos_rutina)

# --- SECCIÓN: PANEL DE CONTROL (Lo que usa el profesor/admin) ---

@app.route('/admin')
def admin_panel():
    """ Simplemente muestra el menú principal del administrador (admin.html) """
    return render_template('admin.html')

@app.route('/registrar_alumno_web', methods=['POST'])
def registrar_alumno_web():
    """ Procesa el formulario de registro de nuevos socios """
    # 'request.form' atrapa lo que el usuario escribió en los cuadritos del HTML
    nombre = request.form['nombre']
    dni = request.form['dni']
    edad = request.form['edad']

    try:
        conexion = sqlite3.connect('gimnasio.db')
        cursor = conexion.cursor()
        # Insertamos el nuevo socio en la tabla alumnos
        cursor.execute('INSERT INTO alumnos (nombre, dni, edad) VALUES (?, ?, ?)', (nombre, dni, edad))
        conexion.commit() # ¡IMPORTANTE! Guarda los cambios físicamente en el archivo .db
        conexion.close()
        return "<h1>✅ Alumno registrado con éxito</h1><a href='/admin'>Volver al panel</a>"
    except Exception as e:
        # Si algo falla (ej: DNI repetido), nos avisa el porqué
        return f"<h1>❌ Error al registrar: {e}</h1><a href='/admin'>Reintentar</a>"

# --- SECCIÓN: GESTIÓN DE EJERCICIOS (Asignar rutinas) ---

@app.route('/asignar')
def vista_asignar():
    """ Prepara el formulario para asignar un ejercicio a un alumno """
    conexion = sqlite3.connect('gimnasio.db')
    cursor = conexion.cursor()
    # Traemos los nombres de todos los ejercicios para llenar el menú desplegable
    cursor.execute('SELECT nombre FROM ejercicios')
    lista_ejercicios = cursor.fetchall()
    conexion.close()
    # Pasamos la lista de ejercicios al HTML para que el admin elija uno
    return render_template('asignar.html', ejercicios=lista_ejercicios)

@app.route('/guardar_rutina_web', methods=['POST'])
def guardar_rutina_web():
    """ Recibe los datos del formulario 'asignar.html' y los guarda en la tabla 'rutinas' """
    dni = request.form['dni']
    ejercicio = request.form['ejercicio']
    dia = request.form['dia']
    series = request.form['series']
    reps = request.form['reps']
    peso = request.form['peso']

    conexion = sqlite3.connect('gimnasio.db')
    cursor = conexion.cursor()
    # Guardamos la relación entre el alumno y su ejercicio
    cursor.execute('''
        INSERT INTO rutinas (dni_alumno, nombre_ejercicio, dia, series, repeticiones, peso)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (dni, ejercicio, dia, series, reps, peso))
    conexion.commit()
    conexion.close()
    return "<h1>✅ Rutina asignada correctamente</h1><a href='/admin'>Volver al Panel</a>"

# --- EL ARRANQUE ---
if __name__ == '__main__':
    # 'debug=True' hace que el servidor se reinicie solo cuando guardas cambios
    app.run(debug=True)