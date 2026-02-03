##Conexion a la base de datos
import mysql.connector
import os
def getConn():
    try:
        conexion = mysql.connector.connect(
            host = os.getenv('MYSQL_ADDON_HOST'),
            user = os.getenv('MYSQL_ADDON_USER'),
            database = os.getenv('MYSQL_ADDON_DB'),
            password = os.getenv('MYSQL_ADDON_PASSWORD'),
            port = os.getenv('MYSQL_ADDON_PORT'),
            
        )
        return conexion
    except Exception as e:
        return "Error en la conexion",e