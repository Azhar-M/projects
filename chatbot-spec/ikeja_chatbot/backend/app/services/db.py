import os
from typing import Any, Dict

import mysql.connector
from mysql.connector import MySQLConnection


def get_db_connection() -> MySQLConnection:
    host = os.environ.get("DB_HOST", "127.0.0.1")
    port = int(os.environ.get("DB_PORT", "3306"))
    user = os.environ.get("DB_USER", "root")
    password = os.environ.get("DB_PASSWORD", "")
    database = os.environ.get("DB_NAME", "appdb")

    conn = mysql.connector.connect(
        host=host,
        port=port,
        user=user,
        password=password,
        database=database,
    )
    return conn


def execute_query(query: str, params: Dict[str, Any] = None):
    connection = get_db_connection()
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute(query, params or {})
        if query.strip().lower().startswith("select"):
            results = cursor.fetchall()
        else:
            connection.commit()
            results = None
        cursor.close()
        return results
    finally:
        connection.close()
