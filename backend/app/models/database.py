from pathlib import Path
import sqlite3
from flask import g, current_app

def db():
    if 'db' not in g:
        DB = Path(current_app.config["DATABASE"])
        DB.parent.mkdir(parents=True, exist_ok=True)
        g.db = sqlite3.connect(DB)
        g.db.row_factory = sqlite3.Row
        g.db.execute('PRAGMA foreign_keys=ON')
        g.db.executescript('''CREATE TABLE IF NOT EXISTS clients(id INTEGER PRIMARY KEY, first_name TEXT NOT NULL,last_name TEXT NOT NULL,phone TEXT NOT NULL,document TEXT UNIQUE,email TEXT,notes TEXT,active INTEGER DEFAULT 1);
        CREATE TABLE IF NOT EXISTS payments(id INTEGER PRIMARY KEY,client_id INTEGER REFERENCES clients(id),plan_id INTEGER,start_date TEXT,end_date TEXT,amount_due INTEGER, canceled INTEGER DEFAULT 0);
        CREATE TABLE IF NOT EXISTS installments(id INTEGER PRIMARY KEY,payment_id INTEGER REFERENCES payments(id),amount INTEGER,day TEXT,method TEXT);
        CREATE TABLE IF NOT EXISTS expenses(id INTEGER PRIMARY KEY,concept TEXT,amount INTEGER,day TEXT,description TEXT);''')
    return g.db

def close(_):
    conn = g.pop('db', None)
    if conn: conn.close()

def rows(sql, args=()):
    return [dict(r) for r in db().execute(sql,args)]
