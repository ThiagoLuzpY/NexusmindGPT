from flask import Flask, request, jsonify
from src.run_batch_analysis import run_batch # ou ajuste conforme seu sys.path
import os

app = Flask(__name__)

@app.route('/executar', methods=['POST'])
def executar_analise():
    data = request.json
    cliente_id = data.get("cliente_id", 1)

    arquivos = [
        "C:/Users/thiago/Downloads/Base Marco 2025 completo.xlsx",
        "C:/Users/thiago/Downloads/Base Abril 2025 completo.xlsx",
        "C:/Users/thiago/Downloads/Base Maio 2025 completo.xlsx",
        "C:/Users/thiago/Downloads/Base Junho 2025 parcial.xlsx"
    ]

    try:
        resultado = run_batch(arquivos, id_cliente=cliente_id)
        return jsonify({"status": "ok", "resposta_final": resultado})
    except Exception as e:
        return jsonify({"status": "erro", "detalhes": str(e)}), 500

@app.route('/', methods=['GET'])
def status():
    return "🚀 API Gateway Flask está rodando."


if __name__ == '__main__':
    app.run(port=5001)
