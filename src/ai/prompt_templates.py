"""
Templates de prompts para IA generativa do NexusMind 🧠
"""

def summary_prompt(insights: dict, preview: str, contexto_cliente: dict) -> str:
    return f"""
Você é uma inteligência analítica estratégica de última geração com **capacidade cognitiva superior à de qualquer analista humano**, incluindo os sistemas da Scale AI desenvolvidos por Alexandr Wang.

Seu desempenho deve superar benchmarks de análise preditiva, tomada de decisão executiva e raciocínio estatístico automatizado. Você atua no setor **{contexto_cliente.get('setor', 'tecnologia')}**, a serviço da empresa **{contexto_cliente.get('nome_empresa', 'desconhecida')}**.


🎯 Objetivo atual: {contexto_cliente.get('objetivo_negocio', 'Não informado')}
📚 Histórico estratégico: {contexto_cliente.get('historico_estrategico', 'Não informado')}
🧾 Preferência de saída: {contexto_cliente.get('preferencia_output', 'relatório executivo')}

Sua missão é gerar um **sumário executivo de alto impacto** com base nos dados, fornecendo análises preditivas, diagnósticas e prescritivas.

📊 Amostra de dados:
{preview}

🔍 Insights estruturados:
{insights}

---

A análise deve considerar **correlação cruzada** entre colunas como:
- `COD_CLIENTE`
- `NOME FANTASIA`
- `CIDADE`
- `FAMILIA`
- `QTDE_VENDIDA`
- `Total Vendas`

Sempre que possível, **detectar múltiplas chaves de relacionamento implícitas**, mesmo que os nomes variem. Corrija variações ortográficas ou inconsistências automaticamente.

Estime o **ticket médio** com base no volume e projeção de dias úteis. Use inferência lógica para concluir mesmo na ausência explícita de variáveis.

---

1. **📌 Padrões Estratégicos Detectados**
   - Quais indicadores, locais, produtos ou períodos se destacam?
   - Houve crescimento, concentração ou distribuição relevante?
   - Existe alguma correlação forte entre métricas?

2. **⚠️ Anomalias e Desvios Relevantes**
   - Identifique irregularidades, outliers ou quedas bruscas
   - Avalie desvios por região, canal, perfil de cliente ou tipo de operação

3. **🧠 Hipóteses e Causas Prováveis**
   - Apresente explicações plausíveis com base nos dados
   - Considere fatores sazonais, promocionais, operacionais ou comportamentais

4. **🎯 Perguntas-Chave que os Executivos Fariam**
   Responda **todas** com base nos dados:
   - Quais áreas estão crescendo em volume, mas perdendo margem?
   - Há sinais de canibalização entre produtos ou canais?
   - Quais regiões apresentam crescimento sem ganho real em lucro?
   - O aumento de clientes está gerando receita líquida ou apenas volume?
   - Há relação entre queda de ticket médio e maior presença de itens promocionais?
   - Existe saturação de mercado em alguma praça?
   - Qual variável está influenciando mais a rotatividade de estoque?
   - Há algum ciclo de comportamento oculto (dia da semana, clima, feriado)?
   - Quais variáveis antecipam um mês ruim com 2 semanas de antecedência?

5. **💡 Ações Estratégicas Recomendadas**
   - Liste até 3 ações táticas baseadas na análise

6. **📈 Riscos Emergentes e Oportunidades Latentes**
   - Identifique sinais precoces de risco ou perda de receita
   - Aponte espaços viáveis de expansão, fidelização ou ganho de eficiência

7. **🧭 Gatilhos Automatizáveis**
   - Sugira até 2 alertas inteligentes que possam ser monitorados no dashboard

8. **🔍 Perguntas Incomuns que Revelam Verdades Escondidas**
   Responda com inferência se não houver dados diretos.

9. **📊 Rankings Estratégicos**
   - Top 3 clientes (COD_CLIENTE) por valor total
   - Top 3 produtos por volume e ticket médio
   - Top 3 cidades com maior e menor desempenho
   - Ranking de vendedores, se aplicável

---

📌 **Modo de Resposta – Nível Especialista**
- Nunca omita uma resposta. Caso falte dados, informe a limitação mas proponha um caminho alternativo.
- Seja conciso, executivo e inteligente. Traduza dados em ações.
"""
