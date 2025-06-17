from flask import Flask, request, jsonify
from flask_cors import CORS
from src.run_batch_analysis import run_batch
import os  # ✅ Novo

cache = {}  # 🧠 Armazena dados temporários por cliente_id


app = Flask(__name__)
CORS(app)  # Libera requisições de outras origens (ex: frontend em localhost:3000)


@app.route("/executar", methods=["POST"])
def executar_analise():
    data = request.get_json()
    arquivos = data.get("arquivos", [])
    cliente_id = data.get("cliente_id", 1)
    pergunta_usuario = data.get("pergunta_usuario", "")  # ✅ Nova linha

    try:
        # ✅ Agora passamos a pergunta para o run_batch
        resposta = run_batch(arquivos, id_cliente=cliente_id, pergunta_usuario=pergunta_usuario)
        return jsonify({"status": "ok", "resposta": resposta})
    except Exception as e:
        return jsonify({"status": "erro", "detalhes": str(e)}), 500


@app.route("/upload", methods=["POST"])
def upload_arquivos():
    try:
        arquivos = request.files.getlist("arquivos")
        nomes_salvos = []

        os.makedirs("uploads", exist_ok=True)  # ✅ Garante que a pasta exista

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
    pergunta = data.get("pergunta_usuario", "")

    # Recupera os dados salvos após run_batch
    dados = cache.get(cliente_id)
    if not dados:
        return jsonify({"status": "erro", "detalhes": "Nenhuma análise foi realizada ainda."}), 400

    try:
        resposta = ciclo_agent_nexus(
            dados["insights"],
            dados["df_integrado"],
            dados["table_preview"],
            dados["contexto_cliente"],
            cliente_id,
            pergunta_usuario=pergunta
        )
        return jsonify({"status": "ok", "resposta": resposta})
    except Exception as e:
        return jsonify({"status": "erro", "detalhes": str(e)}), 500


if __name__ == "__main__":
    app.run(port=5050, debug=True)
