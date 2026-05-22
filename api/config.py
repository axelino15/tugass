import os

DB_HOST = os.getenv("DB_HOST", "inventory-postgres")
DB_NAME = os.getenv("DB_NAME", "barangdb")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.getenv("DB_PASSWORD", "pass123")
