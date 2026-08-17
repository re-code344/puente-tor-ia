FROM python:3.10-slim

# Instalar Tor en el contenedor Linux
RUN apt-get update && apt-get install -y tor && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY . .

# Instalar las librerias de Python
RUN pip install --no-cache-dir -r requirements.txt

# Generar el script de arranque limpio para Tor y la API Flask
RUN echo '#!/bin/bash\ntor &\nsleep 5\ngunicorn --bind 0.0.0.0:$PORT app:app' > start.sh
RUN chmod +x start.sh

CMD ["./start.sh"]
