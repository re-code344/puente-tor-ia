FROM python:3.10-slim

# Instalar Tor
RUN apt-get update && apt-get install -y tor && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY . .
# Cambiado a requisitos.txt para que coincida con tu archivo creado
RUN pip install --no-cache-dir -r requisitos.txt

# Copiar script de inicio para arrancar Tor y la app web juntos
RUN echo '#!/bin/bash\ntor &\nsleep 5\ngunicorn --bind 0.0.0.0:$PORT app:app' > start.sh
RUN chmod +x start.sh

CMD ["./start.sh"]
