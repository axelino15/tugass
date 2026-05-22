#!/bin/bash
set -e
BACKUP_FILE="$1"
echo "Restore database dimulai..."
echo "Volume lama db-data akan diganti."
docker compose down
docker volume rm db-data 2>/dev/null || true
docker volume create db-data
MSYS_NO_PATHCONV=1 docker run --rm \
  -v db-data:/data \
  -v "$(pwd)":/backup \
  alpine tar xzf /backup/${BACKUP_FILE} -C /data
echo "Restore berhasil."
docker compose up -d
echo "Stack dijalankan kembali."
