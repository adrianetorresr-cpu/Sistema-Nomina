# 
import sqlite3

# Así inició el programa de mainRoles.py
# 
# Comenzó en aprender cómo se crea y conecta una base de datos con sqlite3 
# Además de código sencillo de SQL

# sqlite3.connect("nombre_del_db") si no existe la base datos con ese nombre crea una en la
# misma carpeta donde se encuentra el .py . Si sí existe, se crea una "conexión" con ella
conexion = sqlite3.connect("nomina.db")   # .db es una base datos 

cursor = conexion.cursor() 
cursor.execute("""CREATE TABLE IF NOT EXISTS empleados (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    salario REAL NOT NULL,
    """)  # Se crea una tabla llamada empleados donde hay campos de nombre y salarios los cuales
            # no pueden ser "NULL" 
