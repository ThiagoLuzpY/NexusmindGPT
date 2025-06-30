"""
Módulo de geração de sumários inteligentes com controle de uso 💸
Compatível com OpenAI >= 1.0.0
"""

from openai import OpenAI
from src.config.settings import settings
from src.ai.prompt_templates import summary_prompt
from src.memory.memory_manager import buscar_resumos_anteriores

# Instancia o novo client OpenAI
client = OpenAI(api_key=settings.openai_api_key)

# ⚙️ MODELO E LIMITES
GPT_MODEL = "gpt-4"  # 🔄 ou "gpt-4" se quiser mais qualidade
MAX_TOKENS_ALLOWED = 8000    # 💳 Limite total de tokens por sessão
TOKENS_USADOS = 0            # Tokens consumidos nesta execução


def generate_summary(insights: dict, table_preview: str, contexto_cliente: dict, pergunta_usuario: str = "", data_analise: str = "") -> str:
    """
    Gera sumário dinâmico com base nos insights, visualização da tabela e perfil do cliente.
    Inclui fallback de memória se usado isoladamente (sem agent_loop).
    """
    global TOKENS_USADOS

    if not insights or not table_preview or not contexto_cliente:
        return "⚠️ Dados insuficientes para geração de sumário."

    if "historico_resumos" not in contexto_cliente:
        id_cliente = contexto_cliente.get("id_cliente", 1)
        contexto_cliente["historico_resumos"] = buscar_resumos_anteriores(id_cliente, limite=3)

    prompt = summary_prompt(insights, table_preview, contexto_cliente, pergunta_usuario, data_analise)

    import tiktoken
    def estimate_tokens(text: str, model: str = "gpt-4") -> int:
        try:
            enc = tiktoken.encoding_for_model(model)
        except:
            enc = tiktoken.get_encoding("cl100k_base")
        return len(enc.encode(text))

    prompt_tokens_estimado = estimate_tokens(prompt, model=GPT_MODEL)
    max_tokens_por_chamada = MAX_TOKENS_ALLOWED - prompt_tokens_estimado - 200

    if max_tokens_por_chamada <= 0:
        return "⚠️ O prompt ultrapassou o limite de tokens do modelo. Simplifique os dados ou resuma o contexto."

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


def processar_pergunta_usuario(pergunta_usuario: str, contexto_cliente: dict, insights: dict, table_preview: str, data_analise: str, df=None) -> str:
    """
    Executa lógica inteligente para responder à pergunta com base em:
    1. Memória histórica
    2. Insights disponíveis
    3. Análise do dataframe
    4. Fallback com mensagem útil
    """
    from src.simulation.simulator import simular_impacto_ticket, simular_perda_clientes
    from src.ai.prompt_templates import summary_prompt

    if not pergunta_usuario.strip():
        return "❓ Nenhuma pergunta foi enviada para a IA."

    # 🧠 Verifica se a resposta já existe no histórico
    historico = contexto_cliente.get("historico_resumos", [])
    for resumo in historico:
        if pergunta_usuario.lower() in resumo.lower():
            return f"🧠 Resposta recuperada da memória:\n\n{resumo}"

    # 🔍 Verifica se a pergunta tem resposta nos insights
    if any(p in pergunta_usuario.lower() for p in ["correlação", "estatística", "tendência", "média", "moda"]):
        return generate_summary(insights, table_preview, contexto_cliente, pergunta_usuario, data_analise)

    # 🧪 Tentativa de responder com base em simulações
    if "ticket" in pergunta_usuario.lower() and df is not None:
        resultado = simular_impacto_ticket(df)
        return f"📈 Simulação de aumento no ticket médio:\n\n{resultado}"

    if "perda" in pergunta_usuario.lower() and df is not None:
        resultado = simular_perda_clientes(df)
        return f"📉 Simulação de perda de clientes:\n\n{resultado}"

    # ❌ Fallback final
    return "❌ Não foi possível responder com os dados disponíveis. Tente reformular sua pergunta ou adicione mais contexto."


def inferir_mapeamento_colunas(nomes_colunas: list[str], alvos: list[str]) -> dict:
    """
    Usa IA generativa para mapear colunas do DataFrame para funções conhecidas.
    Aplica fallback com heurística caso a IA falhe.
    """
    system_msg = (
        "Você é um analisador de schema de dados. Sua função é analisar uma lista de nomes de colunas e "
        "mapear para categorias padrão como: 'ticket_medio', 'quantidade', 'id_cliente', 'valor_total', 'produto'. "
        "Responda apenas com um dicionário JSON. Use heurísticas sem depender do nome exato."
    )

    user_msg = f"""
Colunas disponíveis:
{nomes_colunas}

Desejados:
{alvos}

Retorne um dicionário onde a chave é o alvo e o valor é a coluna correspondente mais compatível.
    """

    try:
        response = client.chat.completions.create(
            model=GPT_MODEL,
            messages=[
                {"role": "system", "content": system_msg},
                {"role": "user", "content": user_msg}
            ],
            temperature=0.2,
            max_tokens=800
        )
        import json
        resultado = response.choices[0].message.content.strip()
        mapeado = json.loads(resultado)
    except Exception as e:
        print(f"⚠️ Erro ao inferir colunas com IA: {e}")
        mapeado = {}

    # Fallback manual se a IA não detectar corretamente
    nomes_lower = [col.lower() for col in nomes_colunas]
    fallback_map = {
        "ticket_medio": ["ticket", "ticket_medio", "valor_medio"],
        "quantidade": ["qtde", "quantidade", "qtd", "qtd_vendida"],
        "id_cliente": ["cod_cliente", "cliente", "id_cliente"],
        "valor_total": ["total", "total_vendas", "vendas", "valor_total"],
        "produto": ["produto", "nome_produto", "descricao_produto", "produto vendido"]
    }

    for alvo in alvos:
        if alvo not in mapeado or not mapeado[alvo]:
            for padrao in fallback_map.get(alvo, []):
                for col in nomes_colunas:
                    if padrao in col.lower():
                        mapeado[alvo] = col
                        break
                if alvo in mapeado:
                    break

    print("🧩 Mapeamento final de colunas:", mapeado)
    print("📋 Colunas disponíveis:", nomes_colunas)
    return mapeado
