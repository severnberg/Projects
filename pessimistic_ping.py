import psycopg2

conn = psycopg2.connect(
    host="db.ivpkydjxamslhmocjirq.supabase.co",
    dbname="postgres",
    user="postgres",
    password="mhllEE;w|[915@db",
    port=5432,
    sslmode="require"
)

print("✅ Connection successful!")
conn.close()