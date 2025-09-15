import mysql.connector

def obtener_conexion():
    conexion = mysql.connector.connect(
        host="localhost",
        user="root",           # Cambia si usas otro usuario
        password="",# Cambia por tu contraseña
        database="desarrollo_web"
    )
    return conexion
