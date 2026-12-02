import sqlite3
import pytest
from db import DB

@pytest.fixture
def test_db(tmp_path):
    return str(tmp_path / "test_list.db")

def test_create(test_db):
    DB(dbname=test_db,table='users')
    conn = sqlite3.connect(test_db)
    cur = conn.cursor()
    cur.execute("PRAGMA table_info(users)")
    col = [row[1] for row in cur.fetchall()]
    conn.close()
    assert col == ['id','name','age','country','email']

def test_insert(test_db):
    user = DB(name="a",age=30,country="I",email="a@e.com",dbname=test_db)
    result = user.insert()
    assert result == "Data inserted."
    conn = sqlite3.connect(test_db)
    cur = conn.cursor()
    cur.execute("SELECT name, age, country, email FROM users")
    row = cur.fetchone()
    conn.close()
    assert row == ("a", 30, "I", "a@e.com")

def test_db_name(test_db):
    a = DB(name="e",dbname=test_db,table="u")
    re = a.insert()
    assert re == "Data inserted."
    conn = sqlite3.connect(test_db)
    cur = conn.cursor()
    cur.execute("SELECT name FROM u")
    row = cur.fetchone()
    conn.close()
    assert row == ("e",)

def test_db_email(test_db):
    a = DB(email="e@gmail.com",dbname=test_db,table="u")
    re = a.insert()
    assert re == "Data inserted."
    conn = sqlite3.connect(test_db)
    cur = conn.cursor()
    cur.execute("SELECT email FROM u")
    row = cur.fetchone()
    conn.close()
    assert row == ("e@gmail.com",)