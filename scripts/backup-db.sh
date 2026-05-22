#!/bin/bash
set -e
TIMESTAMP=$(date +%Y%m%d-%H%M%S)
BACKUP_FILE="backups/barangdb-backup-${TIMESTAMP}.tar.gz"
echo "Membuat backup volume database..."
echo "Stack akan dihentikan sementara agar backup lebih konsisten."
docker compose down
MSYS_NO_PATHCONV=1 docker run --rm \
  -v db-data:/data \
  -v "$(pwd)/backups":/backup \
  alpine tar czf /backup/barangdb-backup-${TIMESTAMP}.tar.gz -C /data .
echo "Backup berhasil dibuat: ${BACKUP_FILE}"
docker compose up -d
echo "Stack dijalankan kembali."
