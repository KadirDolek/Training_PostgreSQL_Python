import psycopg2
from psycopg2.extras import RealDictCursor

DB_CONFIG ={
    "host": "localhost",
    "database": "shop",
    "user": "postgres",
    "password": "pudding",
    "port": 5432
}

def get_db_connection():
     """Crée une connexion PostgreSQL avec des tuples sous forme de dict"""
     return psycopg2.connect(
          **DB_CONFIG,
          cursor_factory=RealDictCursor #  Permet: row['email'] au lieu de row[0]
     )