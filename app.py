from flask import Flask, jsonify
import mysql.connector
from mysql.connector import Error
from config import DB_CONFIG

app = Flask(__name__)

@app.route('/')
def hello_world():
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        if connection.is_connected():
            cursor = connection.cursor()
            cursor.execute("SELECT NOW();")
            current_time = cursor.fetchone()
            return jsonify({
                "message": "¡Hola Mundo desde Flask y MySQL!",
                "server_time": str(current_time[0])
            })
    except Error as e:
        return jsonify({"error": str(e)})
    finally:
        if 'connection' in locals() and connection.is_connected():
            cursor.close()
            connection.close()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
