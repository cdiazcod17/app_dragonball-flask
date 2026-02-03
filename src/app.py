from flask import Flask,request,render_template,url_for,redirect,jsonify
from dotenv import load_dotenv
from databases.dbconection import getConn
from routes.auth import route_auth
from routes.profile import route_profile
from routes.characters import route_characters
import os
load_dotenv()

app = Flask(__name__)

app.register_blueprint(route_auth)
app.register_blueprint(route_profile)
app.register_blueprint(route_characters)

app.secret_key= os.getenv('SECRETKEY')

@app.route('/')
def index():
    return render_template('index.html',title = 'Inicio')

@app.route('/healthz')
def healthz():
    try:
        conexion = getConn()
        cursor = conexion.cursor()
        cursor.execute("SELECT 1")
        conexion.close()
        return jsonify({"status":"Ok conectado a la base de datos"})
    
    except Exception as e:
        return jsonify('Error en la conexion',e)

if __name__ == '__main__':
    app.run(debug=True)


