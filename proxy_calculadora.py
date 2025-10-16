from flask import Flask, request, jsonify
import requests
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

SERPRO_URL = "https://piloto-cbs.tributos.gov.br/servico/calculadora-consumo/api/calculadora/regime-geral"

@app.route("/", methods=["GET"])
def index():
    return {"status": "ok", "mensagem": "Proxy da Calculadora Tributária ativo."}

@app.route("/regime-geral", methods=["POST"])
def regime_geral():
    try:
        payload = request.get_json(force=True)
        headers = {
            "Content-Type": "application/json; charset=utf-8",
            "User-Agent": "Lecheta-Proxy/1.0"
        }
        r = requests.post(SERPRO_URL, headers=headers, json=payload, timeout=30)
        r.raise_for_status()
        return jsonify(r.json()), r.status_code
    except requests.exceptions.RequestException as e:
        return jsonify({"erro": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
