# Alunos: Virna Anjos, Rebeca Tamara, Airane Dias | Turma: 105039 | Data: 17/12/2026
"""Modelo compartilhado para gerar relatórios em TXT e JSON."""

import json
import os
from datetime import datetime


def criar_cabecalho(modulo, titulo, autores=None):
    """Cria o cabeçalho padrão dos relatórios."""
    return {
        "empresa": "Carangos S/A",
        "modulo": modulo,
        "titulo": titulo,
        "data_geracao": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
        "autores": autores or ["[NOMES DOS ALUNOS]"],
    }


def salvar_relatorio(cabecalho, secoes, dados, resumo, formato):
    """Salva um relatório TXT ou JSON na pasta relatorios."""
    formato = str(formato).lower().strip()
    if formato not in ("txt", "json"):
        raise ValueError("Formato deve ser 'txt' ou 'json'.")

    pasta = "relatorios"
    os.makedirs(pasta, exist_ok=True)
    momento = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    nome = f'{cabecalho.get("modulo", "relatorio")}_{momento}.{formato}'
    caminho = os.path.join(pasta, nome)

    documento = {
        "cabecalho": cabecalho,
        "secoes": secoes,
        "dados": dados,
        "resumo": resumo,
    }

    try:
        if formato == "json":
            with open(caminho, "w", encoding="utf-8") as arquivo:
                json.dump(documento, arquivo, ensure_ascii=False, indent=4, default=str)
        else:
            with open(caminho, "w", encoding="utf-8") as arquivo:
                arquivo.write("=" * 65 + "\\n")
                arquivo.write(f'{cabecalho.get("empresa", "Carangos S/A")}\\n')
                arquivo.write(f'Relatório: {cabecalho.get("titulo", "")}\\n')
                arquivo.write(f'Módulo: {cabecalho.get("modulo", "")}\\n')
                arquivo.write(f'Gerado em: {cabecalho.get("data_geracao", "")}\\n')
                arquivo.write(f'Autores: {", ".join(cabecalho.get("autores", []))}\\n')
                arquivo.write("=" * 65 + "\\n\\n")
                for secao in secoes:
                    arquivo.write(f'{secao.get("titulo", "Seção")}\\n')
                    arquivo.write("-" * 65 + "\\n")
                    for linha in secao.get("linhas", []):
                        arquivo.write(str(linha) + "\\n")
                    arquivo.write("\\n")
                arquivo.write("Resumo dos dados:\\n")
                arquivo.write(json.dumps(resumo, ensure_ascii=False, indent=4, default=str))
                arquivo.write("\\n")
        return caminho
    except OSError as erro:
        raise OSError(f"Falha ao salvar o relatório: {erro}") from erro
