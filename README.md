# NexusMind – Motor de Inteligência Dinâmica

👾 **Descrição:**  
O NexusMind é um motor de inteligência de dados projetado para integrar múltiplas fontes (planilhas, JSON, bancos SQL), gerar análises automáticas e insights preditivos, e oferecer dashboards interativos e relatórios exportáveis.

🚀 **Principais Funcionalidades:**
- ETL inteligente para planilhas CSV/Excel/JSON
- Detecção de schemas e unificação de dados
- Análises automáticas (estatísticas e clustering)
- Integração com IA generativa (ChatGPT API)
- Dashboard em Streamlit
- Geração de relatórios em PDF/Excel

📦 **Estrutura de Pastas:**

````
nexusmind/
├── data/ # Dados de entrada
├── notebooks/ # Notebooks exploratórios
├── reports/ # Relatórios finais
├── src/ # Código-fonte principal
│ ├── ai/ # Integração com IA generativa
│ ├── config/ # Configurações e .env
│ ├── core/ # Lógica central
│ ├── dashboard/ # App Streamlit
│ ├── etl/ # Módulos ETL
│ ├── ml/ # ML leve
│ ├── utils/ # Funções utilitárias
│ └── main.py # Entry point principal
├── tests/ # Testes unitários
├── .env # Variáveis de ambiente (não subir no Git)
├── docker-compose.yml # Ambiente Docker (opcional)
├── requirements.txt
└── README.md
````

🔧 **Instalação:**
```
pip install -r requirements.txt
```

🔑 Variáveis de Ambiente (.env):
```
OPENAI_API_KEY=your_openai_api_key
```

💻 Execução do Projeto:

```
python src/main.py
```

⚠️ Notas:

Lembre-se de configurar a variável OPENAI_API_KEY no .env para integração com o ChatGPT.

Para dashboards: rode streamlit run src/dashboard/app_dashboard.py.

👾 Contato: ```Thiago Luz```

📧 ```thiago.luz.silva1@gmail.com ```

---

### 🐍 3️⃣ `src/main.py`

```python
# src/main.py
"""
Entry point principal do NexusMind – Motor de Inteligência Dinâmica
"""

import os
from dotenv import load_dotenv

# Carrega variáveis de ambiente (.env)
load_dotenv()

def main():
    print("🚀 NexusMind iniciado!")
    openai_key = os.getenv("OPENAI_API_KEY")
    if not openai_key:
        print("⚠️ AVISO: OPENAI_API_KEY não configurada!")
    else:
        print("🔑 OPENAI_API_KEY carregada!")

    print("✅ Setup inicial completo. Pronto para processar dados!")

if __name__ == "__main__":
    main()