import requests, os

API_URL = os.getenv("API_URL", "http://inventory-api:8080")

def get_barang():
    try:
        r = requests.get(f"{API_URL}/barang", timeout=5)
        return r.json().get("data", [])
    except Exception:
        return []

def add_barang(nama, harga):
    requests.post(f"{API_URL}/barang", json={"nama": nama, "harga": harga}, timeout=5)

def delete_barang(id):
    requests.delete(f"{API_URL}/barang/{id}", timeout=5)

def raw_get(path):
    from flask import Response
    r = requests.get(f"{API_URL}{path}", timeout=5)
    return Response(r.content, content_type="application/json")
