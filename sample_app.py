import os
from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

def conectar():
    return mysql.connector.connect(
        host="servidor-bd",
        user="root",
        password=os.environ.get("MYSQL_ROOT_PASSWORD"),
        database=os.environ.get("MYSQL_DATABASE")
    )

@app.route('/')
def index():
    conexion = conectar()
    cursor = conexion.cursor()
    try:
        cursor.execute("SELECT * FROM aprendices")
        aprendices = cursor.fetchall()
        return render_template(
            "index.html",
            aprendices=aprendices,
            mensaje="Conexión exitosa a la base de datos - Deploy automático CI/CD ✅"
        )
    finally:
        cursor.close()
        conexion.close()

@app.route('/registrar', methods=['POST'])
def registrar():
    nombre = request.form['nombre']
    documento = request.form['documento']
    ficha = request.form['ficha']

    conexion = conectar()
    cursor = conexion.cursor()
    try:
        cursor.execute(
            """
            INSERT INTO aprendices
            (nombre_completo, numero_documento, ficha)
            VALUES (%s, %s, %s)
            """,
            (nombre, documento, ficha)
        )
        conexion.commit()
        return redirect('/')
    finally:
        cursor.close()
        conexion.close()

if __name__ == "__main__":
    debug_mode = os.environ.get("FLASK_DEBUG", "False") == "True"
    app.run(host="0.0.0.0", port=5050, debug=debug_mode)  # nosec B104 - necesario para exponer el contenedor Docker