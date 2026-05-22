from flask import Flask, render_template, request, redirect
from services.api_client import get_barang, add_barang, delete_barang, raw_get

app = Flask(__name__)

@app.route("/")
def index():
    barang = get_barang()
    return render_template("index.html", barang=barang)

@app.route("/tambah", methods=["POST"])
def tambah():
    nama  = request.form.get("nama")
    harga = request.form.get("harga")
    add_barang(nama, int(harga))
    return redirect("/")

@app.route("/hapus/<int:id>", methods=["POST"])
def hapus(id):
    delete_barang(id)
    return redirect("/")

@app.route("/api/barang")
def proxy_barang():
    return raw_get("/barang")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
