from sqlalchemy import create_engine

DATABASE_URL = "postgresql://postgres:mhllEE;w|[915@db.ivpkydjxamslhmocjirq.supabase.co:5432/postgres?sslmode=require"

engine = create_engine(DATABASE_URL, pool_pre_ping=True)

with engine.begin() as conn:
    result = conn.execute("SELECT NOW()")
    print("✅ Connection successful!")  # Should print current timestamp