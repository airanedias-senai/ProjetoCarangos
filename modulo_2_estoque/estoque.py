# Alunos: Virna Anjos, Airane Dias, Rebeca Tamara | Turma: 105039 | Data: 17/12/2026
"""Módulo 2 - cadastro, consulta e custos dos insumos."""
from datetime import datetime
import config
import utils
import relatorio_modelo

def chave(texto):
    """Normaliza texto para comparar nomes/códigos."""
    return " ".join(texto.casefold().split())

def cadastrar_insumos(estoque):
    """Cadastra pelo menos dez insumos, evitando códigos e nomes repetidos."""
    while len(estoque) < 10:
        print(f"\nCadastro {len(estoque) + 1}/10")
        codigo = utils.ler_texto("Código: ")
        nome = utils.ler_texto("Nome: ")
        if any(chave(i["codigo"]) == chave(codigo) or chave(i["nome"]) == chave(nome) for i in estoque):
            print("Produto já cadastrado")
            continue
        item = {
            "codigo": codigo, "nome": nome,
            "data_fabricacao": utils.ler_data("Data de fabricação (DD/MM/AAAA): "),
            "fornecedor": utils.ler_texto("Fornecedor: "),
            "quantidade": utils.ler_inteiro("Quantidade em estoque: ", 0),
            "valor_unitario": utils.ler_float("Valor unitário (R$): ", 0, True),
            "consumo_por_veiculo": utils.ler_inteiro("Consumo por veículo: ", 1)
        }
        estoque.append(item)
    return estoque

def pesquisar_insumo(estoque):
    """Pesquisa por código exato ou nome parcial."""
    tipo = utils.ler_opcao("Pesquisar por 1-código ou 2-nome: ", [1, 2])
    termo = chave(utils.ler_texto("Digite o código/nome: "))
    encontrados = [i for i in estoque if
        (chave(i["codigo"]) == termo if tipo == "1" else termo in chave(i["nome"]))]
    if encontrados:
        for item in encontrados:
            print(item)
    else:
        print("Insumo não encontrado.")

def obter_producao(dados_sistema):
    """Obtém média diária real ou usa capacidade ideal quando módulo 1 não rodou."""
    if dados_sistema:
        media = dados_sistema.get("producao_diaria_media",
                dados_sistema.get("media_diaria_real"))
        if media is not None and float(media) > 0:
            return float(media), "Produção diária média real do Módulo 1."
    print(f"Módulo 1 ainda não executado: usando capacidade ideal de {config.CAPACIDADE_IDEAL_DIA} veículos/dia.")
    return float(config.CAPACIDADE_IDEAL_DIA), "Capacidade ideal (Módulo 1 não executado)."

def calcular_estoque(estoque, producao):
    """Calcula valores, custos de consumo, cobertura e custo por veículo."""
    resultados = []
    total_estoque = total_dia = total_semana = total_mes = total_ano = custo_veiculo = 0.0
    for item in estoque:
        consumo_dia = item["consumo_por_veiculo"] * producao
        custo_dia = consumo_dia * item["valor_unitario"]
        cobertura = item["quantidade"] / consumo_dia if consumo_dia > 0 else float("inf")
        valor_estoque = item["quantidade"] * item["valor_unitario"]
        custo_semana = custo_dia * config.DIAS_SEMANA_OPERACAO
        custo_mes = custo_dia * config.DIAS_MES_OPERACAO
        custo_ano = custo_mes * config.MESES_ANO
        situacao = "REPOR" if cobertura < config.DIAS_REPOR_ESTOQUE else "OK"
        custo_veiculo += item["consumo_por_veiculo"] * item["valor_unitario"]
        total_estoque += valor_estoque
        total_dia += custo_dia
        total_semana += custo_semana
        total_mes += custo_mes
        total_ano += custo_ano
        resultados.append(dict(item, valor_estoque=valor_estoque, consumo_diario=consumo_dia,
            custo_diario=custo_dia, custo_semanal=custo_semana, custo_mensal=custo_mes,
            custo_anual=custo_ano, cobertura_dias=cobertura, situacao=situacao))
    resumo = {"valor_total_estoque": total_estoque, "custo_diario_total": total_dia,
        "custo_semanal_total": total_semana, "custo_mensal_total": total_mes,
        "custo_anual_total": total_ano, "custo_insumos_veiculo": custo_veiculo}
    return resultados, resumo

def exibir_resultados(resultados, resumo):
    """Exibe os cálculos em formato monetário brasileiro."""
    for i in resultados:
        cobertura = "infinita" if i["cobertura_dias"] == float("inf") else f'{i["cobertura_dias"]:.2f} dias'
        print(f'\n{i["nome"]} | Estoque: R$ {i["valor_estoque"]:,.2f} | '
              f'Dia: R$ {i["custo_diario"]:,.2f} | Semana: R$ {i["custo_semanal"]:,.2f} | '
              f'Mês: R$ {i["custo_mensal"]:,.2f} | Ano: R$ {i["custo_anual"]:,.2f} | '
              f'Cobertura: {cobertura} | {i["situacao"]}'.replace(",", "X").replace(".", ",").replace("X", "."))
    print("\nTOTAIS:")
    for nome, valor in resumo.items():
        print(f"{nome}: R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))

def gerar_relatorio_estoque(dados, formato="txt"):
    """Monta o conteúdo e solicita a gravação ao modelo único."""
    cabecalho = relatorio_modelo.criar_cabecalho("estoque", "Controle de insumos", ["[NOMES DOS ALUNOS]"])
    linhas = []
    for i in dados["resultados"]:
        cobertura = "infinita" if i["cobertura_dias"] == float("inf") else f'{i["cobertura_dias"]:.2f} dias'
        linhas.append(f'{i["codigo"]} | {i["nome"]} | Estoque R$ {i["valor_estoque"]:.2f} | '
                      f'Dia R$ {i["custo_diario"]:.2f} | Semana R$ {i["custo_semanal"]:.2f} | '
                      f'Mês R$ {i["custo_mensal"]:.2f} | Ano R$ {i["custo_anual"]:.2f} | {cobertura} | {i["situacao"]}')
    secoes = [{"titulo": "INSUMOS E CONSUMO", "linhas": [dados["base_producao"]] + linhas}]
    return relatorio_modelo.salvar_relatorio(cabecalho, secoes, dados, dados["resumo"], formato)

def executar(dados_sistema=None):
    """Executa o menu do estoque e retorna o custo unitário ao main.py."""
    estoque = []
    resultados, resumo = [], {}
    producao, base = obter_producao(dados_sistema or {})
    while True:
        try:
            print("\n=== MÓDULO 2 - ESTOQUE ===")
            print("1-Cadastrar 10 insumos | 2-Pesquisar | 3-Calcular custos | 4-Gerar relatório | 0-Voltar")
            opcao = utils.ler_opcao("Opção: ", [0, 1, 2, 3, 4])
            if opcao == "1":
                cadastrar_insumos(estoque)
            elif opcao == "2":
                pesquisar_insumo(estoque)
            elif opcao == "3":
                if not estoque:
                    print("Cadastre os insumos primeiro.")
                else:
                    resultados, resumo = calcular_estoque(estoque, producao)
                    exibir_resultados(resultados, resumo)
            elif opcao == "4":
                if not resultados:
                    if not estoque:
                        print("Cadastre os insumos primeiro.")
                        continue
                    resultados, resumo = calcular_estoque(estoque, producao)
                dados = {"resultados": resultados, "resumo": resumo, "base_producao": base}
                formato = "txt" if utils.ler_opcao("Relatório 1-TXT / 2-JSON: ", [1, 2]) == "1" else "json"
                caminho = gerar_relatorio_estoque(dados, formato)
                if caminho:
                    print(f"Relatório salvo em: {caminho}")
            else:
                return {"estoque": estoque, "custo_insumos_veiculo": resumo.get("custo_insumos_veiculo", 0.0)}
        except (ValueError, KeyError, IndexError, OSError) as erro:
            print(f"Não foi possível concluir: {erro}. Confira os dados e tente novamente.")
        finally:
            print("Retornando ao menu do estoque...")

if __name__ == "__main__":
    try:
        dados = executar({})
        print("Custo de insumos por veículo:", dados["custo_insumos_veiculo"])
    except KeyboardInterrupt:
        print("\nOperação cancelada pelo usuário.")
