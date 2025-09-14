from flask import Flask
from conexion.conexion import get_connection

app = Flask(__name__)

@app.route('/')
def home():
    return "Aplicación Flask con MySQL funcionando 🚀"

@app.route('/test_db')
def test_db():
    connection = get_connection()
    if connection is not None and connection.is_connected():
        cursor = connection.cursor()
        cursor.execute("SELECT DATABASE();")
        record = cursor.fetchone()
        connection.close()
        return f"Conexión exitosa. Base de datos en uso: {record[0]}"
    else:
        return "Error en la conexión con la base de datos."

if __name__ == '__main__':
    app.run(debug=True)
