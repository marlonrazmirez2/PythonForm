from flask import Flask, request, jsonify
from flask_cors import CORS
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)
CORS(app)  # Permite peticiones desde App Inventor (evita CORS errors)

# Configuración MySQL (cambia con tus datos de PythonAnywhere)
db_config = {
    'host': 'tuusuario.mysql.pythonanywhere-services.com',
    'database': 'tuusuario$controles',  # ej: ifo_41161601$controles pero con $ en PythonAnywhere
    'user': 'tuusuario',
    'password': 'TU_CLAVE_MYSQL'
}

def get_db_connection():
    try:
        conn = mysql.connector.connect(**db_config)
        return conn
    except Error as e:
        print(f"Error conectando a MySQL: {e}")
        return None

# Ruta para listar personas (GET)
@app.route('/listar_personas', methods=['GET'])
def listar_personas():
    conn = get_db_connection()
    if conn is None:
        return jsonify({"error": "Error de conexión a BD"}), 500
    
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT nombre, edad, ciudad, email, fecha_registro FROM personas ORDER BY fecha_registro DESC LIMIT 100")
    resultados = cursor.fetchall()
    cursor.close()
    conn.close()
    
    if not resultados:
        return jsonify({"mensaje": "No hay personas registradas", "datos": []})
    
    return jsonify({"success": True, "datos": resultados})

# Ruta para insertar persona (POST) - ejemplo simple
@app.route('/insertar_persona', methods=['POST'])
def insertar_persona():
    data = request.form  # App Inventor envía como form-urlencoded
    nombre = data.get('nombre', '')
    edad = int(data.get('edad', 0))
    ciudad = data.get('ciudad', '')
    email = data.get('email', '')
    
    if not nombre or edad <= 0 or not ciudad:
        return jsonify({"error": "Faltan datos obligatorios"}), 400
    
    conn = get_db_connection()
    if conn is None:
        return jsonify({"error": "Error de conexión"}), 500
    
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO personas (nombre, edad, ciudad, email) VALUES (%s, %s, %s, %s)",
            (nombre, edad, ciudad, email)
        )
        conn.commit()
        return jsonify({"success": True, "mensaje": "Persona agregada"})
    except Error as e:
        return jsonify({"error": str(e)}), 500
    finally:
        cursor.close()
        conn.close()
# Ruta para listar personas (GET)
@app.route('/actualizar_personas', methods=['PUT'])
   
if __name__ == '__main__':
    app.run(debug=True)
