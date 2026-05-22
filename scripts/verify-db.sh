#!/bin/bash
echo "Memeriksa data barang di database..."
docker compose exec -T db psql -U postgres -d barangdb -c \
  "SELECT id, nama, harga, created_at FROM barang ORDER BY id;"
echo "Jika data muncul, restore berhasil."
