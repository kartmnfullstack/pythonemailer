import sqlite3

DB_PATH = 'list.db'

class DB:
    def __init__(self,name=None,age=None,country=None,email=None,dbname=DB_PATH,table="users"):
        self.dbname = dbname
        self.name = name
        self.age = age
        self.country = country
        self.email = email
        self.table = table
        self._create()

    def _create(self):
        create_conn = sqlite3.connect(self.dbname)
        cur = create_conn.cursor()
        url = f"CREATE TABLE IF NOT EXISTS {self.table} (id INTEGER PRIMARY KEY AUTOINCREMENT,name TEXT,age INTEGER,country TEXT,email TEXT)"
        cur.execute(url)
        create_conn.commit()
        cur.close()
        create_conn.close()

    def insert(self):
        config = sqlite3.connect(self.dbname)
        cur = config.cursor()
        insert_url = f"INSERT INTO {self.table} (name, age, country, email) VALUES (?, ?, ?, ?)"
        data = (self.name,self.age,self.country,self.email)
        cur.execute(insert_url,data)
        config.commit()
        cur.close()
        config.close()
        return "Data inserted."

    def delete(self,record_id):
        config = sqlite3.connect(self.dbname)
        config.row_factory = sqlite3.Row
        cur = config.cursor()
        url = f"DELETE from {self.table} WHERE id = ?"
        cur.execute(url,(record_id,))
        config.commit() 
        cur.close()
        config.close()
        return "Deleted"

    def insertmany(self,records):
        config = sqlite3.connect(self.dbname)
        cur = config.cursor()
        insert_url = f"INSERT INTO {self.table} (name, age, country, email) VALUES (?, ?, ?, ?)"
        cur.executemany(insert_url,records)
        config.commit()
        cur.close()
        config.close()

