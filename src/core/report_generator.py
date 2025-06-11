"""
Módulo de geração de relatórios do NexusMind – Motor de Inteligência Dinâmica
"""

import pandas as pd
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import os
from pathlib import Path

def export_to_excel(df: pd.DataFrame, output_path: str):
    """
    Exporta um DataFrame para um arquivo Excel.

    :param df: DataFrame a ser exportado.
    :param output_path: Caminho do arquivo de saída (ex.: reports/relatorio.xlsx).
    """
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_excel(output_path, index=False)
    print(f"✅ Relatório Excel exportado para {output_path}")

def export_to_pdf(text: str, output_path: str):
    """
    Exporta um texto simples para um arquivo PDF.

    :param text: Texto a ser incluído no PDF.
    :param output_path: Caminho do arquivo de saída (ex.: reports/relatorio.pdf).
    """
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    c = canvas.Canvas(str(output_path), pagesize=letter)
    width, height = letter
    y = height - 50  # Posição inicial vertical

    for line in text.split('\n'):
        c.drawString(50, y, line)
        y -= 15
        if y < 50:  # Nova página se necessário
            c.showPage()
            y = height - 50

    c.save()
    print(f"✅ Relatório PDF exportado para {output_path}")

def generate_text_summary(insights: dict) -> str:
    """
    Gera um resumo em texto a partir dos insights para PDF.

    :param insights: Dicionário de insights.
    :return: Texto resumido.
    """
    lines = ["Relatório de Insights do NexusMind", "=" * 40, ""]
    lines.append("📊 Estatísticas básicas:")
    for col, stats in insights["basic_stats"].items():
        lines.append(f"• {col}: {stats}")

    lines.append("\n📈 Correlações:")
    for col, corr in insights["correlations"].items():
        lines.append(f"• {col}: {corr}")

    lines.append("\n🔢 Contagens de valores:")
    for col, counts in insights["value_counts"].items():
        lines.append(f"• {col}: {counts}")

    return "\n".join(lines)
