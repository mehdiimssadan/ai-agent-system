import psycopg2
import os
from dotenv import load_dotenv
import hashlib

load_dotenv()

class DatabaseManager:
    def __init__(self):
        self.conn = psycopg2.connect(os.getenv("DATABASE_URL"))
        self.cur = self.conn.cursor()

    def generate_hash(self, title, deadline):
        """Crée un ID unique pour éviter les doublons d'AO."""
        combined = f"{title}_{deadline}".encode()
        return hashlib.sha256(combined).hexdigest()

    def save_tender(self, data):
        """Sauvegarde un AO seulement s'il n'existe pas déjà (via le Hash)."""
        hash_id = self.generate_hash(data['title'], data['deadline'])
        try:
            self.cur.execute(
                "INSERT INTO tenders (hash_id, title, source_url, deadline) VALUES (%s, %s, %s, %s) ON CONFLICT (hash_id) DO NOTHING",
                (hash_id, data['title'], data['source_url'], data['deadline'])
            )
            self.conn.commit()
        except Exception as e:
            print(f"Erreur insertion: {e}")
            self.conn.rollback()

    def close(self):
        self.cur.close()
        self.conn.close()