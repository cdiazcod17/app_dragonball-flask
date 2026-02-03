import jwt
from os import getenv
from datetime import datetime,timedelta,timezone
from flask import redirect, url_for,session,request,jsonify
from functools import wraps

def write_token(data:dict):
    token = jwt.encode(payload=({**data,"exp":datetime.now(tz=timezone.utc)+timedelta(minutes=15)}),key=getenv('SECRETKEY'), algorithm='HS256')
    return token

def validate_token(token):
    try:
        

            
        jwt.decode(token, key=getenv('SECRETKEY'), algorithms=['HS256'])  # ✅ String
        return True
    except jwt.ExpiredSignatureError:
        print("⏰ TOKEN EXPIRADO")
        return False
    except jwt.InvalidTokenError as e:
        print(f"🔒 INVALID TOKEN: {e}")
        return False

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        print(f"🔍 Session: {session}")  # Debug
        print(f"🔍 Token existe: {'token' in session}")
        
        if 'token' not in session:
            print("❌ No token → login")
            return redirect(url_for('route_auth.login'))
            
        if not validate_token(session['token']):
            print("❌ Token inválido → login")
            session.clear()
            return redirect(url_for('route_auth.login'))
        
        print("✅ Token OK")
        return f(*args, **kwargs)
    return decorated_function
