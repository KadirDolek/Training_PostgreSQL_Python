import bcrypt
from datetime import datetime
import re
import psycopg2
from db import get_db_connection

class User():
    def __init__(self,email, first_name, last_name, password, role="customer"):
        self.email= email
        self.first_name = first_name,
        self.last_name = last_name,
        self.password= password
        self.role = role
        self.id = None
        self.created_at = None

    def validate(self):
        """"Valide les champs avant sauvegarde"""
        if not self.email or '@' not in self.email:
            raise ValueError('Entrez un email valide')
        if len(self.password) < 6:
            raise ValueError("Mot de passe trop court (min 6 caractères)")
        if not self.first_name or not self.last_name:
            raise ValueError("Prénom et nom obligatoire")
        if self.role not in ['customer', 'admin']:
            raise ValueError("Rôle non défini")
        return True
    
    def hash_password(self):
        """"Hache le mot de passe et le stocke"""
        self.password = self.password.encode('utf-8')
        self.password_hash = bcrypt.hashpw(self.password, bcrypt.gensalt())

        #Ensuite on clean
        self.password = None

    def check_password(self, plain_password):
        """Vérifie le mot de passe (utile pour la connexion plus tard)"""
        if not self.password_hash:
            return False
        return bcrypt.checkpw(plain_password.encode('utf-8'), self.password_hash)
    
    def save(self):
        """Sauvegarde l'utilisateur dans la base (INSERT)"""
        self.validate()
        self.hash_password()

        conn = get_db_connection()
        try:
            with conn: 
                with conn.cursor() as cur:
                    cur.execute("""
                        INSERT INTO users (email, password_hash, first_name, last_name, role)
                        VALUES (%s, %s, %s, %s, %s)
                        RETURNING id, created_at
                    """, (
                        self.email,
                        self.password_hash,
                        self.first_name,
                        self.last_name,
                        self.role
                    ))
                    row = cur.fetchone()
                    self.id = row['id']
                    self.created_at = row['created_at']
                print(f"utilisateur {self.email} crée avec ID = {self.id}")
        except psycopg2.IntegrityError as e:
            if "unique constraint" in str(e).lower():
                raise ValueError("Cet email est déjà utilisé.")
            else:
                raise
        except Exception as e:
            print("❌ Erreur lors de la sauvegarde :", str(e))
            raise
        finally:
            conn.close()

    def __str__(self):
        return f"User(id={self.id}, email={self.email}, name={self.first_name} {self.last_name})"