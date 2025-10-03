import os
from dataclasses import dataclass


@dataclass
class DatabaseSettings:
    host: str
    port: int
    user: str
    password: str
    database: str


def load_settings() -> DatabaseSettings:
    return DatabaseSettings(
        host=os.environ.get("DB_HOST", "127.0.0.1"),
        port=int(os.environ.get("DB_PORT", "3306")),
        user=os.environ.get("DB_USER", "root"),
        password=os.environ.get("DB_PASSWORD", ""),
        database=os.environ.get("DB_NAME", "appdb"),
    )
