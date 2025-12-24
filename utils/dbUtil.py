from dotenv import load_dotenv
import psycopg2.pool
import os

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

pool = psycopg2.pool.SimpleConnectionPool(
    minconn=1,
    maxconn=10,
    dsn=DATABASE_URL
)

def get_Conn():
    return pool.getconn()

def release_Conn(conn):
    pool.putconn(conn)