from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

def obtener_rutina_db(dni):
    conexion = sqlite3.connect('gimnasio.db')
    cursor = conexion.cursor()
    cursor.execute('''
        SELECT nombre_ejercicio, dia, series, repeticiones, peso 
        FROM rutinas WHERE dni_alumno = ?
    ''', (dni,))
    rutinas = cursor.fetchall()
    conexion.close()
    return rutinas

@app.route('/')
def inicio():
    return "<h1>Bienvenido al Gym de Messi. Ve a /rutina/102030</h1>"

@app.route('/rutina/<dni>')
def ver_rutina(dni):
    datos_rutina = obtener_rutina_db(dni)
    # Le pasamos los datos al archivo HTML
    return render_template('rutina.html', dni=dni, ejercicios=datos_rutina)

if __name__ == '__main__':
    app.run(debug=True)