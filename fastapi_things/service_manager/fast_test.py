# main.py
from __future__ import annotations

import os
import json 
import mysql.connector

from typing import Tuple
from fastapi import FastAPI,APIRouter,Depends
from pydantic import BaseModel
from mysql.connector import MySQLConnection




default_prop_path = r"C:\Users\User\Documents\azhar_local_code\ikeja\projects\fastapi_things\service_manager\prop.json"
prop_path = os.getenv("FASTAPI_PROP_PATH", default_prop_path)

def load_db() -> Tuple[MySQLConnection, object]:
    with open(prop_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    con = mysql.connector.connect(
       host = data["mysql_hostname"],
       user = data["mysql_username"],
       password = data["mysql_password"],
       port = data["mysql_port"]
    )
    cur = con.cursor(dictionary=True)

    return con,cur

def db_dep():
    con,cur = load_db()
    try:
        yield con,cur
    finally:
        try:
            cur.close()
        finally:
            con.close()

app = FastAPI(
    title="Tester API",
    # docs_url=None,
    # redoc_url=None,
    # openapi_url=None,
)

@app.get("/ping")
def ping():
    return {"ok": True}

@app.get("/db/ping")
def db_ping(db= Depends(db_dep)):

    con,cur = db
    
    cmd = '''SELECT 1'''
    cur.execute(cmd)

    row = cur.fetchone()
    if row:
        return {"status":"up"}
    return {"status": "down"}

@app.get("/db/info")
def db_info(db=Depends(db_dep)):
    con, cur = db

    cmd = '''SELECT DATABASE() AS db, 
            VERSION() AS version'''

    cur.execute(cmd)
    row = cur.fetchone()
    if row is None:
        return {"database": None, "version": None}
    return {"database": row.get("db"), "version": row.get("version")}



if __name__ == "__main__":
    import uvicorn

    uvicorn.run("fast_test:app", host="127.0.0.1", port=8000, reload=True)
