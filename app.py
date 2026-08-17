from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

# Enrutamiento hacia los puertos locales de la red Tor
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
        return jsonify({"error": "URL invalida o no es .onion"}), 400
        
    try:
        # Peticion segura con timeout de 30 segundos
        response = requests.get(url, proxies=PROXIES, timeout=30)
        return jsonify({"html": response.text})
    except Exception as e:
        return jsonify({"error": str(e)}), 500
