#!/bin/bash
echo "Menguji pemisahan network Docker Compose..."

echo ""
echo "1. Menguji web -> inventory-postgres"
docker compose exec -T web python -c \
  "import socket; socket.getaddrinfo('inventory-postgres', 5432)" \
  && echo "GAGAL: web seharusnya tidak bisa akses db" \
  || echo "OK: web tidak dapat mengakses inventory-postgres. Ini sesuai desain."

echo ""
echo "2. Menguji api -> inventory-postgres"
docker compose exec -T api python -c \
  "import socket; socket.getaddrinfo('inventory-postgres', 5432)" \
  && echo "OK: api dapat mengakses inventory-postgres melalui backend network." \
  || echo "GAGAL: api seharusnya bisa akses db"

echo ""
echo "3. Menguji web -> inventory-api"
docker compose exec -T web python -c \
  "import socket; socket.getaddrinfo('inventory-api', 8080)" \
  && echo "OK: web dapat mengakses inventory-api melalui frontend network." \
  || echo "GAGAL: web seharusnya bisa akses api"

echo ""
echo "Ringkasan pengujian:"
echo "  - web -> inventory-postgres: expected failed"
echo "  - api -> inventory-postgres: expected success"
echo "  - web -> inventory-api:      expected success"
