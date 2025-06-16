# src/api/main_api.py
from fastapi import FastAPI
from core.insights import gerar_insights_completos
from db.cliente_context import buscar_contexto_cliente
from ai.generative_api import generate_summary


app = FastAPI(title="NexusVortex API 🚀")

@app.get("/insights/{cliente_id}")
def obter_insights(cliente_id: int):
    contexto_cliente = buscar_contexto_cliente(cliente_id)
    insights_json = gerar_insights_completos(contexto_cliente)
    return insights_json

from pydantic import BaseModel

class SummaryInput(BaseModel):
    insights: dict
    preview: str
    contexto_cliente: dict

@app.post("/resumo")
def gerar_resumo(input: SummaryInput):
    resposta = generate_summary(
        insights=input.insights,
        table_preview=input.preview,
        contexto_cliente=input.contexto_cliente
    )
    return {"resumo": resposta}


