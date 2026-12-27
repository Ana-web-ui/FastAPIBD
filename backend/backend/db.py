import os

import oracledb
from dotenv import load_dotenv

load_dotenv()

# Configuração de conexão com o banco Oracle
conn = oracledb.connect(
    user=os.getenv("ORACLE_USER"),
    password=os.getenv("ORACLE_PASSWORD"),
    dsn=os.getenv("ORACLE_DSN"),
)

def create_user(username: str, email: str, password_hash: str):
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO USERS_FASTAPI (USERNAME, EMAIL, PASSWORD_HASH)
        VALUES (:username, :email, :password_hash)
    """, [username, email, password_hash])
    conn.commit()
    cursor.close()

def get_user_by_username(username: str):
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM USERS_FASTAPI WHERE USERNAME = :username", [username])
    result = cursor.fetchone()
    cursor.close()
    return result
