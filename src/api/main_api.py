# src/api/main_api.py
from fastapi import FastAPI
from src.core.insights import gerar_insights_completos
from src.db.cliente_context import buscar_contexto_cliente
from src.ai.generative_api import generate_summary
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))



app = FastAPI(title="NexusVortex API 🚀")

@app.get("/insights/{id_cliente}")
def obter_insights(id_cliente: int):
    contexto_cliente = buscar_contexto_cliente(id_cliente)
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


