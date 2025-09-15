from flask import Flask, request, jsonify
from Conexion.conexion import obtener_conexion

app = Flask(__name__)

# ---------- RUTAS CRUD ---------- #

# CREATE - Agregar usuario
@app.route('/usuarios', methods=['POST'])
def crear_usuario():
    data = request.json
    nombre = data['nombre']
    mail = data['mail']
    
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("INSERT INTO usuarios (nombre, mail) VALUES (%s, %s)", (nombre, mail))
    conexion.commit()
    cursor.close()
    conexion.close()
    
    return jsonify({"mensaje": "Usuario creado exitosamente"}), 201


# READ - Listar usuarios
@app.route('/usuarios', methods=['GET'])
def obtener_usuarios():
    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)
    cursor.execute("SELECT * FROM usuarios")
    usuarios = cursor.fetchall()
    cursor.close()
    conexion.close()
    return jsonify(usuarios)


# READ - Obtener un usuario por id
@app.route('/usuarios/<int:id_usuario>', methods=['GET'])
def obtener_usuario(id_usuario):
    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)
    cursor.execute("SELECT * FROM usuarios WHERE id_usuario = %s", (id_usuario,))
    usuario = cursor.fetchone()
    cursor.close()
    conexion.close()
    
    if usuario:
        return jsonify(usuario)
    else:
        return jsonify({"mensaje": "Usuario no encontrado"}), 404


# UPDATE - Actualizar usuario
@app.route('/usuarios/<int:id_usuario>', methods=['PUT'])
def actualizar_usuario(id_usuario):
    data = request.json
    nombre = data['nombre']
    mail = data['mail']
    
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("UPDATE usuarios SET nombre = %s, mail = %s WHERE id_usuario = %s", (nombre, mail, id_usuario))
    conexion.commit()
    cursor.close()
    conexion.close()
    
    return jsonify({"mensaje": "Usuario actualizado correctamente"})


# DELETE - Eliminar usuario
@app.route('/usuarios/<int:id_usuario>', methods=['DELETE'])
def eliminar_usuario(id_usuario):
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("DELETE FROM usuarios WHERE id_usuario = %s", (id_usuario,))
    conexion.commit()
    cursor.close()
    conexion.close()
    
    return jsonify({"mensaje": "Usuario eliminado exitosamente"})


# ---------- RUTA DE PRUEBA ---------- #
@app.route('/')
def home():
    return "API CRUD de Usuarios con Flask y MySQL"


if __name__ == '__main__':
    app.run(debug=True)
