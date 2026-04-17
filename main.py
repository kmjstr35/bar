import polars as pl
import numpy as np
import psycopg2
from psycopg2.extras import execute_values
from pgvector.psycopg2 import register_vector
# db에 데이터 채우는 스크립트...
def main():
    with psycopg2.connect("dbname='postgres' user='kmjstr35' host='localhost'") as conn:
        register_vector(conn)
        df = pl.read_parquet('./wiki-000.parquet').select(pl.col("title"),
                                                          pl.col("text"),
                                                          pl.col("embedding"))
        with conn.cursor() as cur:
            query = "INSERT INTO vectordb (title, text, embedding) VALUES %s"
            try:
                execute_values(
                    cur,
                    query,
                    argslist=df.rows(),
                    page_size=500,
                )
                conn.commit()
            except Exception as e:
                conn.rollback()
                print(f"error: {e}")
                raise
            


if __name__ == "__main__":
    main()
