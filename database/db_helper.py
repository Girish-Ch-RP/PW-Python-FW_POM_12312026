import pyodbc
from config.settings import (
    DB_SERVER,
    DB_PORT,
    DB_NAME,
    DB_USER,
    DB_PASSWORD,
    DB_DRIVER,
    DB_TRUST_SERVER_CERTIFICATE
)

class DBHelper:

    def __init__(self):
        self.connection=None

    def connect(self):

        connection_string=(
            f"DRIVER={{{DB_DRIVER}}};"
            f"SERVER={DB_SERVER},{DB_PORT};"
            f"DATABASE={DB_NAME};"
            f"UID={DB_USER};"
            f"PWD={DB_PASSWORD};"
            "Encrypt=yes;"
            "TrustServerCertificate=no;"
            "Connection Timeout=30;"
        )


        self.connection = pyodbc.connect(connection_string,timeout=10)

        return self.connection

    def execute_query(self,query,params=None):
        cursor = self.connection.cursor()
        cursor.execute(query,params or ())
        return cursor.fetchall()

    def execute_update(self,query,params=None):
        cursor = self.connection.cursor()
        cursor.execute(query,params or ())
        self.connection.commit()
        return cursor.rowcount


    def fetch_one(self, query,params=None):
        cursor= self.connection.cursor()
        cursor.execute(query,params or ())
        return cursor.fetchone()

    def fetch_All(self, query,params=None):
        cursor= self.connection.cursor()
        cursor.execute(query,params or ())
        return cursor.fetchall()


    def insert(self, query, params=None):
        cursor = self.connection.cursor()
        cursor.execute(query, params or ())
        self.connection.commit()
        return cursor.rowcount

    def delete(self, query, params=None):
        cursor = self.connection.cursor()
        cursor.execute(query, params or ())
        self.connection.commit()
        return cursor.rowcount

    def update(self, query, params=None):
        cursor = self.connection.cursor()
        cursor.execute(query, params or ())
        self.connection.commit()
        return cursor.rowcount

    def close(self):
        if self.connection:
            self.connection.close()
            self.connection=None