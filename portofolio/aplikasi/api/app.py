from flask import Flask, jsonify
import psycopg

app = Flask(__name__)

@app.get("/produk")
def produk():
    with psycopg.connect("host=db dbname=toko user=postgres password=GANTI_PASSWORD") as conn:
        rows = conn.execute("SELECT id, nama FROM produk ORDER BY id").fetchall()
    return jsonify([{"id": r[0], "nama": r[1]} for r in rows])
