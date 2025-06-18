from flask import Flask, request, jsonify
from flask_cors import CORS
from src.run_batch_analysis import run_batch
from src.ai.generative_api import generate_summary  # ✅ Import direto para perguntas
from memory.cache import cache  # ✅ Cache compartilhado entre módulos
import os

app = Flask(__name__)
CORS(app)

@app.route("/executar", methods=["POST"])
def executar_analise():
    data = request.get_json()
    arquivos = data.get("arquivos", [])
    cliente_id = data.get("cliente_id", 1)
    pergunta_usuario = data.get("pergunta_usuario", "")  # ✅ Pode estar vazio na análise inicial

    try:
        resposta = run_batch(arquivos, id_cliente=cliente_id, pergunta_usuario=pergunta_usuario)
        return jsonify({"status": "ok", "resposta": resposta})
    except Exception as e:
        return jsonify({"status": "erro", "detalhes": str(e)}), 500

@app.route("/upload", methods=["POST"])
def upload_arquivos():
    try:
        arquivos = request.files.getlist("arquivos")
        nomes_salvos = []

        os.makedirs("uploads", exist_ok=True)

        for arquivo in arquivos:
            caminho = os.path.join("uploads", arquivo.filename)
            arquivo.save(caminho)
            nomes_salvos.append(caminho)

        return jsonify({"status": "ok", "arquivos_salvos": nomes_salvos})
    except Exception as e:
        return jsonify({"status": "erro", "detalhes": str(e)}), 500

@app.route("/perguntar", methods=["POST"])
def perguntar_ia():
    data = request.get_json()
    cliente_id = data.get("cliente_id", 1)
    pergunta_usuario = data.get("pergunta_usuario", "")  # ✅ Corrigido: campo correto vindo do frontend

    try:
        if cliente_id not in cache:
            return jsonify({"status": "erro", "detalhes": "Nenhuma análise anterior encontrada para esse cliente."}), 400

        dados = cache[cliente_id]

        resposta = generate_summary(
            insights=dados["insights"],
            table_preview=dados["table_preview"],
            contexto_cliente=dados["contexto_cliente"],
            pergunta_usuario=pergunta_usuario,
            data_analise=dados["data_analise"]
        )

        return jsonify({"status": "ok", "resposta": resposta})
    except Exception as e:
        return jsonify({"status": "erro", "detalhes": str(e)}), 500


from flask import Flask, request, jsonify
from memory.cache import cache  # ✅ Correto agora
import pandas as pd


@app.route("/graficos", methods=["GET"])
def graficos():
    try:
        cliente_id = int(request.args.get("cliente_id"))
        if cliente_id not in cache:
            return jsonify({"erro": "Cliente não encontrado no cache."}), 404

        df = cache[cliente_id]["df_integrado"]

        # Gráfico 1: Ranking por Cidade
        ranking_cidade = (
            df.groupby("CIDADE")["Total Vendas"]
            .sum()
            .sort_values(ascending=False)
            .head(5)
            .reset_index()
            .rename(columns={"Total Vendas": "vendas"})
            .to_dict(orient="records")
        )

        # Gráfico 2: Ticket Médio por Canal (UF)
        ticket_uf = (
            df.groupby("UF")
            .apply(lambda x: (x["Total Vendas"].sum() / x["QTDE_VENDIDA"].sum()) if x["QTDE_VENDIDA"].sum() > 0 else 0)
            .reset_index(name="ticket_medio")
            .sort_values("ticket_medio", ascending=False)
            .head(5)
            .to_dict(orient="records")
        )

        # Gráfico 3: Projeção de vendas por mês
        df["DATA FATURAMENTO"] = pd.to_datetime(df["DATA FATURAMENTO"], errors="coerce")
        df["mes"] = df["DATA FATURAMENTO"].dt.strftime("%b")
        df["ano"] = df["DATA FATURAMENTO"].dt.year
        vendas_mes = (
            df.groupby(["ano", "mes"])["Total Vendas"]
            .sum()
            .reset_index()
            .sort_values(["ano", "mes"])
        )
        vendas_mes["label"] = vendas_mes["mes"]
        vendas_linha = vendas_mes[["label", "Total Vendas"]].rename(columns={"Total Vendas": "vendas"}).to_dict(orient="records")

        return jsonify({
            "ranking_cidade": ranking_cidade,
            "ticket_uf": ticket_uf,
            "vendas_mes": vendas_linha
        })

    except Exception as e:
        return jsonify({"erro": str(e)}), 500



if __name__ == "__main__":
    app.run(port=5050, debug=True)
