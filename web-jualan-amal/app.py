
from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
import sqlite3

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

def get_db():
    conn = sqlite3.connect("toko.db")
    return conn

@app.on_event("startup")
async def startup():
    conn = get_db()
    conn.executescript('''
        CREATE TABLE IF NOT EXISTS products (id INTEGER PRIMARY KEY, name TEXT, price REAL, stock INTEGER);
        INSERT OR IGNORE INTO products VALUES (1, 'Produk Amal A', 50000, 10);
    ''')
    conn.close()

@app.get("/", response_class=HTMLResponse)
async def read_root():
    return '''
    <html>
        <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@tabler/core@latest/dist/css/tabler.min.css">
        <body class="p-4">
            <h1>Toko Amal</h1>
            <div class="card" style="width: 18rem;">
                <div class="card-body">
                    <h5 class="card-title">Produk Amal A</h5>
                    <p class="card-text">Harga: 50.000</p>
                    <button class="btn btn-primary" onclick="buy(1)">Beli</button>
                </div>
            </div>
        </body>
    </html>
    '''
