import pymysql

def obtener_conexion():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="123456", 
        database="fastapi_michelle",
        cursorclass=pymysql.cursors.DictCursor
    )
    