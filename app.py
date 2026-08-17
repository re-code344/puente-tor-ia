from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

# Configurar túnel hacia el Tor local del contenedor
PROXIES = {
    'http': 'socks5h://127.0.0.1:9050',
    'https': 'socks5h://127.0.0.1:9050'
}

@app.route('/scrape', methods=['POST'])
def scrape():
    data = request.get_json()
    if not data:
        return jsonify({"error": "No se recibieron datos JSON"}), 400
        
    url = data.get('url')
    
    if not url or not url.endswith('.onion'):
        return jsonify({"error": "URL inválida o no es .onion"}), 400
        
    try:
        # Petición segura a través de Tor con timeout de 30s
        response = requests.get(url, proxies=PROXIES, timeout=30)
        return jsonify({"html": response.text})
    except Exception as e:
        return jsonify({"error": str(e)}), 500
