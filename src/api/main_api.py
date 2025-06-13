# src/api/main_api.py
from fastapi import FastAPI
from core.insights import gerar_insights_completos
from db.cliente_context import buscar_contexto_cliente

app = FastAPI(title="NexusVortex API 🚀")

@app.get("/insights/{cliente_id}")
def obter_insights(cliente_id: int):
    contexto_cliente = buscar_contexto_cliente(cliente_id)
    insights_json = gerar_insights_completos(contexto_cliente)
    return insights_json
