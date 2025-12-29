import os
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

# Load database URL from .env
load_dotenv()
DATABASE_URL = os.getenv("SUPABASE_DB_URL")

# Create SQLAlchemy engine
engine = create_engine(DATABASE_URL, pool_pre_ping=True)

# Test connection, create table, insert row, verify
try:
    with engine.begin() as conn:
        # Create test table
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS test_connection (
                id SERIAL PRIMARY KEY,
                message TEXT,
                created_at TIMESTAMP DEFAULT NOW()
            )
        """))

        # Insert a test row
        conn.execute(text("INSERT INTO test_connection (message) VALUES (:msg)"),
                     {"msg": "Hello from Python 🎉"})

        # Retrieve latest row
        result = conn.execute(text("SELECT * FROM test_connection ORDER BY created_at DESC LIMIT 1"))
        row = result.fetchone()
        print("✅ Test insert successful:", row)

except Exception as e:
    print("❌ Connection or query failed:", e)
