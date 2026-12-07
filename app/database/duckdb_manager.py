
import duckdb
import pandas as pd


class DuckDBManager:

    def __init__(self, database_path=":memory:"):
        self.connection = duckdb.connect(database=database_path)

    def load_dataframe(self, df: pd.DataFrame):
        if not isinstance(df, pd.DataFrame):
            raise TypeError("Input must be a pandas DataFrame.")

        self.connection.register("_incoming_dataframe", df)

        try:
            self.connection.execute("""
                CREATE OR REPLACE TABLE dataset AS
                SELECT * FROM _incoming_dataframe
            """)
        finally:
            self.connection.unregister("_incoming_dataframe")

    def run_query(self, sql: str) -> pd.DataFrame:
        if not isinstance(sql, str) or not sql.strip():
            raise ValueError("SQL query cannot be empty.")

        return self.connection.execute(sql).fetchdf()

    def close(self):
        self.connection.close()
