from flask import request, jsonify
import socket
from db import get_db_connection
from validators import validate_barang

def register_routes(app):

    @app.route("/health")
    def health():
        try:
            conn = get_db_connection()
            conn.close()
            db_status = "connected"
        except Exception:
            db_status = "disconnected"
        return jsonify({
            "status": "ok",
            "database": db_status,
            "api_hostname": socket.gethostname()
        })

    @app.route("/barang", methods=["GET"])
    def list_barang():
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT id, nama, harga, created_at FROM barang ORDER BY id;")
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return jsonify({
            "data": [{"id": r[0], "nama": r[1], "harga": r[2], "created_at": str(r[3])} for r in rows],
            "meta": {"api_hostname": socket.gethostname(), "count": len(rows)}
        })

    @app.route("/barang", methods=["POST"])
    def add_barang():
        data = request.get_json()
        errors = validate_barang(data)
        if errors:
            return jsonify({"errors": errors}), 400
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO barang(nama, harga) VALUES(%s,%s) RETURNING id;",
            (data["nama"], data["harga"])
        )
        new_id = cur.fetchone()[0]
        conn.commit()
        cur.close()
        conn.close()
        return jsonify({"id": new_id, "nama": data["nama"], "harga": data["harga"]}), 201

    @app.route("/barang/<int:id>", methods=["DELETE"])
    def delete_barang(id):
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("DELETE FROM barang WHERE id = %s;", (id,))
        conn.commit()
        cur.close()
        conn.close()
        return jsonify({"deleted": id})
