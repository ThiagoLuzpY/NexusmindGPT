from flask import Flask, request, jsonify
from flask_cors import CORS
from src.run_batch_analysis import run_batch
from src.memory.cache import cache
from src.ai.generative_api import processar_pergunta_usuario
from src.memory.memory_manager import buscar_resumos_anteriores
from src.etl.extractor import extract_data
from src.etl.etl_pipeline import clean_data
from src.core.insights import gerar_insights_completos
from src.ai.generative_api import generate_summary
import pandas as pd
from src.db.resultados_graficos import buscar_resultados_graficos
from werkzeug.utils import secure_filename
import os

app = Flask(__name__)
CORS(app)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return "🚀 NexusMind Flask API Online"

# 🔄 ROTA DE UPLOAD ADICIONADA
@app.route("/upload", methods=["POST"])
def upload_arquivos():
    if "arquivos" not in request.files:
        return jsonify({"erro": "Nenhum arquivo enviado."}), 400

    arquivos_salvos = []
    arquivos = request.files.getlist("arquivos")
    for arquivo in arquivos:
        nome_seguro = secure_filename(arquivo.filename)
        caminho = os.path.join(UPLOAD_FOLDER, nome_seguro)
        arquivo.save(caminho)
        arquivos_salvos.append(caminho)

    return jsonify({"arquivos_salvos": arquivos_salvos})


@app.route("/executar", methods=["POST"])
def executar_analise():
    data = request.get_json()
    arquivos = data.get("arquivos", [])
    id_cliente = data.get("id_cliente", 1)
    pergunta_usuario = data.get("pergunta_usuario", "")

    try:
        resposta = run_batch(arquivos, id_cliente=id_cliente, pergunta_usuario=pergunta_usuario)
        return jsonify({"status": "ok", "resposta": str(resposta)})
    except Exception as e:
        return jsonify({"status": "erro", "detalhes": str(e)}), 500

#
@app.route("/perguntar", methods=["POST"])
def perguntar_ia():
    data = request.get_json()
    id_cliente = data.get("id_cliente", 1)
    pergunta_usuario = data.get("pergunta_usuario", "")

    try:
        if id_cliente not in cache:
            return jsonify({
                "status": "erro",
                "detalhes": "Nenhuma análise anterior encontrada para esse cliente."
            }), 400

        dados = cache[id_cliente]

        resposta = generate_summary(
            insights=dados["insights"],
            table_preview=dados["table_preview"],
            contexto_cliente=dados["contexto_cliente"],
            pergunta_usuario=pergunta_usuario
        )

        return jsonify({"resposta": resposta})

    except Exception as e:
        return jsonify({"erro": f"Erro ao consultar IA: {str(e)}"}), 500


@app.route("/graficos", methods=["GET"])
def graficos_dashboard():
    id_cliente = int(request.args.get("id_cliente", 1))
    dados_db = buscar_resultados_graficos(id_cliente)

    if not dados_db:
        return jsonify({"erro": "Cliente não possui dados salvos"}), 404

    try:
        # Ajusta nomes esperados pelo frontend
        grafico_barra = [
            {"name": item.get("PRODUTO", "Desconhecido"), "vendas": item["vendas"]}
            for item in dados_db["ranking_produtos"]
        ]

        grafico_linha = dados_db["vendas_mes"]

        ranking_cidade = [
            {"cidade": "Rio de Janeiro", "vendas": 16876},
            {"cidade": "São Paulo", "vendas": 10321}
        ]

        ticket_canal = [
            {"canal": item["UF"], "ticketMedio": item["ticket_medio"]}
            for item in dados_db["ticket_uf"]
        ]

        projecao = dados_db["previsao_vendas"]
        projecao_atual = f"Previsão de vendas para {projecao['mes_previsto']}: R$ {projecao['vendas_estimadas']:.2f}"

        return jsonify({
            "grafico_barra": grafico_barra,
            "grafico_linha": grafico_linha,
            "rankingCidade": ranking_cidade,
            "ticketCanal": ticket_canal,
            "projecaoAtual": projecao_atual
        })

    except Exception as e:
        return jsonify({"erro": f"Erro ao montar gráficos: {str(e)}"}), 500


if __name__ == "__main__":
    app.run(port=5050)
