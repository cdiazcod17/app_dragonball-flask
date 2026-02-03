from flask import render_template,redirect,flash,url_for,Blueprint,request
from jwt_functions.jwt_function import login_required
import requests
import json
from dotenv import load_dotenv
from databases.dbconection import getConn


load_dotenv()
API = 'https://dragonball-api.com/api/characters'

def getCharacters():
    response = requests.get(API)
    if response.status_code == 200:
        data = response.json()
        characters = data['items']
        return characters
    else:
        return f'error al consultar el API {response.status_code}'
    

route_characters = Blueprint('route_characters',__name__, url_prefix='/api')
api_characters =getCharacters()

@route_characters.route('/characters',methods = ['GET'])
@login_required
def characters_view():
    search_query = request.args.get('q','').strip()
    if search_query:
        filtered = [c for c in api_characters if search_query.lower() in c['name'].lower()]
    else:
        filtered = api_characters
    return render_template('characters.html', characters=filtered, search_query=search_query)