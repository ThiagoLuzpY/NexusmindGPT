"""
Módulo de geração de sumários inteligentes com controle de uso 💸
Compatível com OpenAI >= 1.0.0
"""

from openai import OpenAI
from config.settings import settings
from ai.prompt_templates import summary_prompt

# Instancia o novo client OpenAI
client = OpenAI(api_key=settings.openai_api_key)

# ⚙️ MODELO E LIMITES
GPT_MODEL = "gpt-3.5-turbo"  # 🔄 ou "gpt-4" se quiser mais qualidade
MAX_TOKENS_ALLOWED = 5000    # 💳 Limite total de tokens por sessão
TOKENS_USADOS = 0            # Tokens consumidos nesta execução


def generate_summary(insights: dict, table_preview: str) -> str:
    global TOKENS_USADOS

    if not insights or not table_preview:
        return "⚠️ Dados insuficientes para geração de sumário."

    prompt = summary_prompt(insights, table_preview)

    max_tokens_por_chamada = min(400, MAX_TOKENS_ALLOWED - TOKENS_USADOS)

    if max_tokens_por_chamada <= 0:
        return "⚠️ Limite de tokens atingido para esta sessão. Testes encerrados."

    try:
        response = client.chat.completions.create(
            model=GPT_MODEL,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.4,
            max_tokens=max_tokens_por_chamada
        )

        TOKENS_USADOS += max_tokens_por_chamada
        print(f"📉 Tokens usados até agora: {TOKENS_USADOS}/{MAX_TOKENS_ALLOWED}")
        return response.choices[0].message.content.strip()

    except Exception as e:
        print(f"❌ Erro ao gerar sumário: {e}")
        return "❌ Falha ao conectar com a IA."
