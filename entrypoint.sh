#!/bin/sh

echo "⏳ Esperando entorno..."

# Migraciones
echo "📦 Aplicando migraciones..."
python manage.py makemigrations --noinput
python manage.py migrate --noinput

# Ingesta (solo si no existe vectorstore)
if [ ! -d "vectorstore/chroma_db" ]; then
    echo "🧠 Ejecutando ingestión inicial..."
    python ingest.py
else
    echo "✅ Vectorstore ya existe, omitiendo ingestión."
fi

# Levantar servidor
echo "🚀 Iniciando servidor Django..."
python manage.py runserver 0.0.0.0:8000