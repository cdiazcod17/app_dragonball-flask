from flask import redirect,url_for,render_template,request,Blueprint,flash,session
from dotenv import load_dotenv
import os
from werkzeug.security import check_password_hash,generate_password_hash
from databases.dbconection import getConn
from jwt_functions.jwt_function import write_token
load_dotenv()

route_auth = Blueprint('route_auth',__name__)


@route_auth.route('/register', methods=['GET'])
def register():
    if 'token' in session:
        flash('Para registrar un nuevo usuario debe finalizar la sesion actual','warning')
        return redirect(url_for('route_profile.dashboard'))
    return render_template('register.html', title='Register')

@route_auth.route('/register',methods = ['POST'])
def register_form():
    username = request.form.get('username').strip().lower() 
    email = request.form.get('email')
    password = request.form.get('password') 
    verify_password = request.form.get('verify_password') 
    print(username)
    print(email)
    print(password)
    print(verify_password)
    
    if not username or not email or not password or not verify_password:
        flash('Todos los campos son obligatorios','danger')
        return redirect(url_for('route_auth.register_form'))
    
    if password != verify_password:
        flash('La contrasena no es igual, verifique los datos ingresados','danger')
        return redirect(url_for('route_auth.register_form'))
    
    try:
        password_hash = generate_password_hash(password)
        conexion = getConn()
        cursor = conexion.cursor()
        #validar si el usuario existe
        cursor.execute('SELECT * FROM users WHERE email = %s ',(email,))
        user = cursor.fetchone()
        if user:
            flash('El email {} ya esta siendo utilizado, por favor inicie sesion o registrese con otro email'.format(email),'danger')
            return redirect(url_for('route_auth.register_form'))
        cursor.execute('INSERT INTO users (name,email,password_hash) VALUES (%s,%s,%s)',(username,email,password_hash))
        conexion.commit()
        flash('Usuario registrado exitosamente. Bienvenido {}'.format(user['name']),'success')               
        return render_template('dashboard.html',title= 'dashboard')
    except Exception as e:
        flash("Error al registrar usuario, intente nuevamente {}".format(e),'danger')
        return redirect(url_for('route_auth.register_form'))
    finally:
        conexion.close()
        

@route_auth.route('/login', methods = ['GET'])
def login():
    if 'token' in session:
        return redirect(url_for('route_profile.dashboard'))
    return render_template('login.html',title= 'login')

@route_auth.route('/login', methods = ['POST'])
def login_form():    
    email = request.form.get('email','').strip().lower()
    password = request.form.get('password','')
    
    if not email or not password:
        flash('User and password are required','danger')
        return redirect(url_for('route_auth.login'))
    
    try:
        conexion = getConn()
        cursor = conexion.cursor(dictionary=True)
        cursor.execute('SELECT * FROM users where email = %s',(email,))
        user = cursor.fetchone()
        conexion.close()
        print(user)
        
        if not user:
            flash('El usuario no existe','danger')
            return redirect(url_for('route_auth.login'))
        
        if not check_password_hash(user['password_hash'],password):
            flash('Error en la contrasena ingresada, verifique el dato','danger')
            return redirect(url_for('route_auth.login'))
        
        try:
            data = {"user_id":user['id'],"email":user['email']}            
            #Genero token            
            token = write_token(data)
            #Sesion
            session['token'] = token
            session['email'] = email
            session['user_id'] = user['id']
  
            flash(f'¡Bienvenido {user["name"]}!', 'success')
            return redirect(url_for('route_profile.dashboard'))
        except Exception as e:
            print(e)
            return redirect(url_for('route_auth.login'))
        
    except Exception as e:
        flash('Error en la conexion','danger')
        conexion.close()
        print(e)
        return redirect(url_for('route_auth.login'))    
    finally:
        if conexion:
            conexion.close()
    
@route_auth.route('/logout')
def logout():
    if session:
        session.clear()
        flash('Logout exitoso','success')
        return redirect(url_for('route_auth.login'))
    return redirect(url_for('route_auth.login'))
    
    
