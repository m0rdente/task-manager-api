import os
import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:1234@localhost:5432/taskdb")

def get_connection():
    return psycopg2.connect(DATABASE_URL, cursor_factory=RealDictCursor)