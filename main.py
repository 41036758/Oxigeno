from fastapi import FastAPI
from pydantic import BaseModel
import mysql.connector

app = FastAPI()

db_config = {
    "host": "sql10.freesqldatabase.com",
    "user": "sql10808760",
    "password": "UB2V9jpPNn",
    "database": "sql10808760",
    "port": 3306
}

class Usuario(BaseModel):
    nombre: str
    email: str

@app.post("/insertar_usuario")
def insertar(usuario: Usuario):
    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()
        query = "INSERT INTO usuarios (nombre, email) VALUES (%s, %s)"
        cursor.execute(query, (usuario.nombre, usuario.email))
        conn.commit()
        cursor.close()
        conn.close()
        return {"success": True}
    except Exception as e:
        return {"success": False, "error": str(e)}
