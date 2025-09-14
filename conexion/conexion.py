import mysql.connector
from mysql.connector import Error

def get_connection():
    try:
        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password='tu_password',  # 🔹 cámbialo por tu clave real de MySQL
            database='desarrollo_web'  # 🔹 o el nombre de tu proyecto
        )
        return connection
    except Error as e:
        print(f"Error al conectar a MySQL: {e}")
        return None
