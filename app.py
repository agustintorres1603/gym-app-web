from flask import Flask, render_template, request, redirect, url_for, flash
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
    # Ahora la página de inicio es el Login
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def procesar_login():
    dni = request.form['dni']
    password = request.form['password']

    conexion = sqlite3.connect('gimnasio.db')
    cursor = conexion.cursor()
    # Buscamos al alumno que coincida con DNI Y Password
    cursor.execute('SELECT * FROM alumnos WHERE dni = ? AND password = ?', (dni, password))
    alumno = cursor.fetchone()
    conexion.close()

    if alumno:
        # Si existe, lo mandamos a ver su rutina
        return redirect(f'/rutina/{dni}')
    else:
        # Si los datos están mal, lo mandamos de vuelta al login con un error
        return "<h1>❌ DNI o Contraseña incorrectos</h1><a href='/'>Reintentar</a>"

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
    nombre = request.form['nombre']
    dni = request.form['dni']
    edad = request.form['edad']
    password = request.form['password'] # <--- Atrapamos la clave

    try:
        conexion = sqlite3.connect('gimnasio.db')
        cursor = conexion.cursor()
        # Agregamos 'password' y un '?' extra en la orden SQL
        cursor.execute('''
            INSERT INTO alumnos (nombre, dni, edad, password) 
            VALUES (?, ?, ?, ?)
        ''', (nombre, dni, edad, password))
        
        conexion.commit()
        conexion.close()
        return "<h1>✅ Socio creado con clave!</h1><a href='/admin'>Volver</a>"
    except Exception as e:
        return f"<h1>❌ Error: {e}</h1>"

# --- SECCIÓN: GESTIÓN DE EJERCICIOS (Asignar rutinas) ---

@app.route('/asignar')
def vista_asignar():
    conexion = sqlite3.connect('gimnasio.db')
    cursor = conexion.cursor()
    
    cursor.execute('SELECT nombre FROM ejercicios')
    ejercicios = [f[0] for f in cursor.fetchall()]
    
    cursor.execute('SELECT nombre, dni FROM alumnos')
    alumnos = cursor.fetchall() 
    
    conexion.close()
    return render_template('asignar.html', ejercicios=ejercicios, alumnos=alumnos)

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

@app.route('/logout')
def logout():
    """ 
    Esta función saca al socio de su rutina 
    y lo manda de vuelta a la pantalla de Login.
    """
    return redirect(url_for('inicio'))

# --- EL ARRANQUE ---
if __name__ == '__main__':
    # 'debug=True' hace que el servidor se reinicie solo cuando guardas cambios
    app.run(debug=True)