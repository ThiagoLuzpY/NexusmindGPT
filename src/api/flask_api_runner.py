from flask import Flask, request, jsonify
from flask_cors import CORS
from src.run_batch_analysis import run_batch
from src.memory.cache import cache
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
    data = request.json
    arquivos = data.get("arquivos", [])
    id_cliente = data.get("id_cliente", 1)
    pergunta = data.get("pergunta_usuario", "")

    if not arquivos:
        return jsonify({"erro": "Nenhum arquivo enviado."}), 400

    try:
        resposta = run_batch(arquivos, id_cliente=id_cliente, pergunta_usuario=pergunta)
        return jsonify({"resposta": resposta})
    except Exception as e:
        return jsonify({"erro": f"Erro na execução da análise: {str(e)}"}), 500

#
@app.route("/perguntar", methods=["POST"])
def perguntar_ia():
    from src.agents.agent_loop import ciclo_agent_nexus
    from src.memory.memory_manager import buscar_resumos_anteriores
    from src.db.log_decisoes import registrar_decisao
    from src.ai.generative_api import generate_summary

    data = request.get_json()
    cliente_id = data.get("cliente_id", 1)
    pergunta_usuario = data.get("pergunta_usuario", "")

    try:
        dados = cache.get(cliente_id)

        if dados:
            resposta_final = ciclo_agent_nexus(
                insights=dados["insights"],
                df=dados["df_integrado"],
                table_preview=dados["table_preview"],
                contexto_cliente=dados["contexto_cliente"],
                id_cliente=cliente_id,
                pergunta_usuario=pergunta_usuario
            )

            registrar_decisao(cliente_id, str(dados["insights"]), resposta_final)

        else:
            # Fallback simplificado apenas com resumos (sem dados estruturados)
            historico = buscar_resumos_anteriores(cliente_id)
            if not historico:
                raise ValueError("Nenhuma análise anterior encontrada no cache ou no histórico.")

            contexto_fallback = {
                "resumo_recente": historico[-1] if isinstance(historico, list) else historico,
                "nome_empresa": "Cliente desconhecido",
                "objetivos_negocio": "Não especificados (fallback)",
                "setor": "Desconhecido"
            }

            resposta_final = generate_summary(
                insights={"nota": "⚠️ Sem dados atuais, usando apenas histórico textual."},
                table_preview="Dados indisponíveis.",
                contexto_cliente=contexto_fallback,
                pergunta_usuario=pergunta_usuario
            )

        return jsonify({"status": "ok", "resposta": resposta_final})

    except Exception as e:
        import traceback
        print("🔴 ERRO /perguntar:\n", traceback.format_exc())
        return jsonify({"status": "erro", "detalhes": str(e)}), 500




@app.route("/graficos", methods=["GET"])
def graficos_dashboard():
    id_cliente = int(request.args.get("cliente_id", 1))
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
