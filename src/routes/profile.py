from flask import render_template,Blueprint,session,request,redirect,url_for
import requests
import json
from dotenv import load_dotenv
from jwt_functions.jwt_function import login_required,validate_token

load_dotenv()

route_profile = Blueprint('route_profile',__name__, url_prefix='/api')

@route_profile.route('/dashboard')
@login_required
def dashboard():
    user_email = session['email']
    user_id = session['user_id'] 
    user_nickname = user_email.split('@')[0]
    return render_template('dashboard.html', user_nickname=user_nickname)



