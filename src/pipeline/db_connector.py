import psycopg2
from psycopg2.extras import RealDictCursor
from contextlib import contextmanager
from config.settings import settings

@contextmanager
def get_db_connection():
    connection = psycopg2.connect(settings.DATABASE_URL, cursor_factory=RealDictCursor)
    try:
        yield connection
    finally:
        connection.close()

def init_database_tables():
    """Run infrastructure setup parameters once to provision table structure schemas."""
    query = """
    CREATE TABLE IF NOT EXISTS corporate_financials (
        ticker VARCHAR(10),
        fiscal_year INT,
        revenue BIGINT,
        net_income BIGINT,
        total_assets BIGINT,
        total_liabilities BIGINT,
        equity BIGINT,
        ingested_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        PRIMARY KEY (ticker, fiscal_year)
    );
    """
    with get_db_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute(query)
        conn.commit()