from flask import Flask, render_template, request, redirect, url_for, session # NUEVO: Importamos session
import sqlite3
import os

# Inicializamos la aplicación
app = Flask(__name__)

# NUEVO: Clave secreta para cifrar las sesiones y proteger la integridad de los datos
app.secret_key = 'SGE_institucional_clave_segura_2026'

# --- SECCIÓN: FUNCIONES DE AYUDA (Comunicación con Base de Datos) ---

def obtener_rutina_db(dni):
    """ Recupera la planificación de entrenamiento según el identificador del socio """
    conexion = sqlite3.connect('gimnasio.db')
    cursor = conexion.cursor()
    cursor.execute('''
        SELECT nombre_ejercicio, dia, series, repeticiones, peso 
        FROM rutinas WHERE dni_alumno = ?
    ''', (dni,))
    rutinas = cursor.fetchall()
    conexion.close()
    return rutinas

# --- SECCIÓN: ACCESO DE USUARIOS (Autenticación y Seguridad) ---

@app.route('/')
def inicio():
    # Página de acceso institucional (Login)
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def procesar_login():
    dni = request.form['dni']
    password = request.form['password']

    conexion = sqlite3.connect('gimnasio.db')
    cursor = conexion.cursor()
    cursor.execute('SELECT * FROM alumnos WHERE dni = ? AND password = ?', (dni, password))
    alumno = cursor.fetchone()
    conexion.close()

    if alumno:
        # MODIFICADO: En lugar de pasar el DNI por URL, lo guardamos en la sesión segura
        session['usuario_dni'] = dni
        return redirect(url_for('ver_rutina'))
    else:
        # MODIFICADO: Mensaje profesional de error
        return "<h1>❌ Error de autenticación: Credenciales no válidas.</h1><a href='/'>Reintentar</a>"

@app.route('/rutina') # MODIFICADO: Ruta protegida (ya no requiere <dni> en la URL)
def ver_rutina():
    # NUEVO: Bloqueo de seguridad. Si no hay sesión iniciada, redirige al inicio.
    if 'usuario_dni' not in session:
        return redirect(url_for('inicio'))
    
    # Obtenemos el DNI desde la sesión, no desde la barra de direcciones (más seguro)
    dni = session['usuario_dni']
    datos_rutina = obtener_rutina_db(dni)
    
    return render_template('rutina.html', dni=dni, ejercicios=datos_rutina)

# --- SECCIÓN: GESTIÓN ADMINISTRATIVA (Panel de Control) ---

@app.route('/admin')
def admin_panel():
    """ Acceso al menú de gestión administrativa """
    return render_template('admin.html')

@app.route('/registrar_alumno_web', methods=['POST'])
def registrar_alumno_web():
    nombre = request.form['nombre']
    dni = request.form['dni']
    edad = request.form['edad']
    password = request.form['password']

    try:
        conexion = sqlite3.connect('gimnasio.db')
        cursor = conexion.cursor()
        cursor.execute('''
            INSERT INTO alumnos (nombre, dni, edad, password) 
            VALUES (?, ?, ?, ?)
        ''', (nombre, dni, edad, password))
        conexion.commit()
        conexion.close()
        return "<h1>✅ Registro exitoso: El socio ha sido incorporado.</h1><a href='/admin'>Volver</a>"
    
    except sqlite3.IntegrityError: # <--- ESTO ES LO NUEVO
        return "<h1>⚠️ Error: El DNI ya está registrado en el sistema.</h1><a href='/admin'>Intentar con otro</a>"
    except Exception as e:
        return f"<h1>❌ Error inesperado: {e}</h1><a href='/admin'>Volver</a>"

# --- SECCIÓN: PLANIFICACIÓN DE ENTRENAMIENTO ---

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
    """ Almacena la planificación técnica en la base de datos """
    dni = request.form['dni']
    ejercicio = request.form['ejercicio']
    dia = request.form['dia']
    series = request.form['series']
    reps = request.form['reps']
    peso = request.form['peso']

    conexion = sqlite3.connect('gimnasio.db')
    cursor = conexion.cursor()
    cursor.execute('''
        INSERT INTO rutinas (dni_alumno, nombre_ejercicio, dia, series, repeticiones, peso)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (dni, ejercicio, dia, series, reps, peso))
    conexion.commit()
    conexion.close()
    # MODIFICADO: Mensaje profesional
    return "<h1>✅ Planificación actualizada correctamente.</h1><a href='/admin'>Volver al Panel</a>"

@app.route('/logout')
def logout():
    """ 
    Finaliza la sesión del usuario y limpia los registros temporales del servidor.
    """
    # NUEVO: Eliminamos los datos de la sesión para cerrar el acceso
    session.pop('usuario_dni', None)
    return redirect(url_for('inicio'))

# --- SECCIÓN: GESTIÓN DE CONTENIDO (Funciones para el Profesor) ---

@app.route('/ver_todas_rutinas')
def ver_todas_rutinas():
    """ 
    Muestra una lista global de todas las rutinas asignadas 
    para que el profesor pueda supervisar y gestionar.
    """
    conexion = sqlite3.connect('gimnasio.db')
    cursor = conexion.cursor()
    # Traemos el ID de la rutina (importante para borrar) y los datos del alumno y ejercicio
    cursor.execute('''
        SELECT rutinas.id, alumnos.nombre, rutinas.nombre_ejercicio, rutinas.dia, rutinas.dni_alumno
        FROM rutinas 
        JOIN alumnos ON rutinas.dni_alumno = alumnos.dni
    ''')
    todas_las_rutinas = cursor.fetchall()
    conexion.close()
    return render_template('gestion_rutinas.html', rutinas=todas_las_rutinas)

@app.route('/eliminar_rutina/<int:id_rutina>')
def eliminar_rutina(id_rutina):
    """ 
    Elimina un registro de entrenamiento específico basado en su ID único.
    """
    conexion = sqlite3.connect('gimnasio.db')
    cursor = conexion.cursor()
    cursor.execute('DELETE FROM rutinas WHERE id = ?', (id_rutina,))
    conexion.commit()
    conexion.close()
    # Una vez eliminado, redirigimos a la lista global para ver los cambios
    return redirect(url_for('ver_todas_rutinas'))

# --- INICIO DE SERVICIOS ---
if __name__ == '__main__':
    app.run(debug=True)