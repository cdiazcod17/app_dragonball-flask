Dragon Ball Dashboard

✨ Descripción
Aplicación Fullstack Flask con autenticación JWT que consume la Dragon Ball API para mostrar personajes en un dashboard protegido.

Funcionalidades:

✅ Registro/Login/Logout (JWT + MySQL)

✅ Dashboard protegido con personajes

✅ Tarjetas responsive con filtros

✅ Session management seguro

🚀 Características Técnicas
text
Frontend: HTML/CSS/JS puro 
Backend: Flask + Blueprints + JWT
Base datos: MySQL 
API Externa: Dragon Ball API (58 personajes)
Autenticación: JWT tokens + Session
Estructura: Modular con blueprints
📂 Estructura Proyecto
text
htmlflask_blueprint_apirequests/
├── src/
│   ├── app.py                 # App principal
│   ├── routes/
│   │   ├── auth.py           # Login/Register/Logout
│   │   └── profile.py        # Dashboard protegido
│   ├── jwt_functions/
│   │   └── jwt_function.py   # JWT encode/decode
│   ├── databases/
│   │   └── dbconection.py    # MySQL
│   └── templates/
│       ├── layout.html
│       ├── login.html
│       ├── register.html
│       └── dashboard.html
├── .env                      # SECRETKEY
└── README.md
🛠️ Instalación Local
Clona repositorio:

bash
git clone https://github.com/cdiazcod17/app_dragonball-flask.git
cd dragonball-flask-app
Entorno virtual:

bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate  # Windows
Dependencias:

bash
pip install flask PyJWT python-dotenv Werkzeug mysql-connector-python requests
Base de datos MySQL:

sql
CREATE DATABASE dragonball_db;
CREATE TABLE users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(50),
    email VARCHAR(100) UNIQUE,
    password_hash VARCHAR(255)
);
Configura .env:

text
SECRETKEY=tu-clave-super-secreta-2026
DB_HOST=localhost
DB_USER=root
DB_PASS=tu_password
DB_NAME=dragonball_db
Ejecuta:

bash
python src/app.py
Visita: http://127.0.0.1:5000/login

🔐 Funcionamiento
text
1. Registro/Login → JWT token → Session
2. Dashboard → @login_required verifica token
3. API Dragon Ball → 58 personajes con imágenes
4. Filtros + Tarjetas responsive
5. Logout → Limpia session
📱 Frontend
Tarjetas Glassmorphism con hover 3D

Navegación responsive

SweetAlert2 notificaciones

CSS Puro (sin frameworks externos)

🐛 Problemas Comunes
Error	Solución
KeyError 'token'	Configura app.secret_key
JWT DecodeError	Verifica SECRETKEY en .env
Session vacía	Usa redirect después login
📈 Próximas Mejoras
 Paginación infinita

 Favoritos por usuario

 Filtros raza/KI

 Dark/Light mode

 Deploy Docker

👨‍💻 Autor
Carlos Díaz
GitHub | Portfolio

Desarrollado durante Formación Profesional DWES/DWEC 2026
Licencia: MIT © cdiazcod17