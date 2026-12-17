# Aluna: Rebeca Tamara | Equipe: Rebeca Tamara, Airane Dias e Virna Anjos
# Turma: 105039 - Desenvolvimento de Sistemas | Data: 17/12/2026
"""Módulo 3 - Financeiro da Carangos S/A.

Controla despesas fixas mensais, custo unitário de fabricação (ideal e real),
preço de venda, receita, custo total, lucro bruto (mensal e anual) e ponto de
equilíbrio, gerando relatórios em TXT ou JSON via relatorio_modelo.py.
"""

import math
import config
import utils
import relatorio_modelo


MARGEM_LUCRO = getattr(config, "MARGEM_LUCRO", 0.50)
AUTORES = ["Rebeca Tamara"]


def formatar_moeda(valor):
    """Formata um número float no padrão monetário brasileiro (R$ 1.234,56)."""
    texto = f"{float(valor):,.2f}"
    return "R$ " + texto.replace(",", "X").replace(".", ",").replace("X", ".")


def formatar_numero(valor, casas=2):
    """Formata um número float com vírgula decimal e ponto de milhar."""
    texto = f"{float(valor):,.{casas}f}"
    return texto.replace(",", "X").replace(".", ",").replace("X", ".")


def formatar_percentual(valor):
    """Formata uma razão decimal (ex.: 0.50) como percentual com 2 casas."""
    return f"{formatar_numero(valor * 100, 2)}%"


def cadastrar_despesas_fixas():
    """Lê as despesas fixas mensais obrigatórias (valores >= 0) e calcula o total."""
    print("\n--- Cadastro de Despesas Fixas Mensais ---")
    agua = utils.ler_float("Água (R$): ", minimo=0)
    luz = utils.ler_float("Luz (R$): ", minimo=0)
    salarios = utils.ler_float("Salários (R$): ", minimo=0)
    impostos = utils.ler_float("Impostos (R$): ", minimo=0)

    total = agua + luz + salarios + impostos
    return {
        "agua": agua,
        "luz": luz,
        "salarios": salarios,
        "impostos": impostos,
        "total_despesas_fixas": total,
    }


def obter_custo_insumos(dados_sistema):
    """Obtém o custo de insumos por veículo do Módulo 2 ou solicita ao usuário."""
    if isinstance(dados_sistema, dict) and dados_sistema.get("custo_insumos_veiculo") is not None:
        try:
            valor = float(dados_sistema["custo_insumos_veiculo"])
            if valor < 0:
                raise ValueError("o custo de insumos recebido é negativo")
        except (ValueError, TypeError) as erro:
            print(f"Aviso: dado do Módulo 2 inválido ({erro}). Informe manualmente.")
        else:
            print(f"Custo de insumos por veículo obtido do Módulo 2: {formatar_moeda(valor)}")
            return valor, "Módulo 2 (automático)"

    print("\nAviso: custo de insumos do Módulo 2 não disponível.")
    valor = utils.ler_float("Informe o custo de insumos por veículo (R$): ", minimo=0)
    return valor, "Informado manualmente"


def obter_producao_mensal_real(dados_sistema):
    """Obtém a produção mensal real do Módulo 1 ou solicita ao usuário."""
    if isinstance(dados_sistema, dict) and dados_sistema.get("producao_mensal_real") is not None:
        try:
            producao = float(dados_sistema["producao_mensal_real"])
            if producao < 0:
                raise ValueError("a produção mensal recebida é negativa")
        except (ValueError, TypeError) as erro:
            print(f"Aviso: dado do Módulo 1 inválido ({erro}). Informe manualmente.")
        else:
            print(f"Produção mensal real obtida do Módulo 1: {formatar_numero(producao)} veículos/mês")
            return producao, "Módulo 1 (automático)"

    print("\nAviso: produção mensal real do Módulo 1 não disponível.")
    producao = utils.ler_float("Informe a produção mensal real (veículos/mês): ", minimo=0)
    return producao, "Informado manualmente"


def calcular_financeiro(
    despesas,
    custo_insumos_veiculo,
    producao_mensal_real,
    origem_insumos="Informado manualmente",
    origem_producao="Informado manualmente",
):
    """Executa todos os cálculos financeiros com float, sem arredondar intermediários."""
    if custo_insumos_veiculo < 0:
        raise ValueError("O custo de insumos por veículo não pode ser negativo.")
    if producao_mensal_real < 0:
        raise ValueError("A produção mensal real não pode ser negativa.")

    capacidade_ideal = float(config.CAPACIDADE_IDEAL_3_TURNOS_MES)
    meses_ano = float(config.MESES_ANO)
    despesas_fixas = float(despesas["total_despesas_fixas"])

    if capacidade_ideal == 0:
        raise ZeroDivisionError("A capacidade ideal mensal configurada é zero.")
    if producao_mensal_real == 0:
        raise ZeroDivisionError(
            "A produção mensal real é zero. Não é possível calcular o custo unitário real."
        )

    # Custo unitário ideal = despesas fixas / capacidade ideal (700) + insumos por veículo
    custo_unit_ideal = (despesas_fixas / capacidade_ideal) + custo_insumos_veiculo

    # Preço de venda = custo unitário ideal * (1 + margem de lucro de 50%)
    preco_venda = custo_unit_ideal * (1.0 + MARGEM_LUCRO)

    # Custo unitário real = despesas fixas / produção mensal real + insumos por veículo
    custo_unit_real = (despesas_fixas / producao_mensal_real) + custo_insumos_veiculo

    # Diferença mostra quanto a produção abaixo (ou acima) da capacidade altera cada unidade
    diferenca_custo_unit = custo_unit_real - custo_unit_ideal

    # Receita, custo total e lucro bruto (mensal e anual) na produção real
    receita_mensal = preco_venda * producao_mensal_real
    custo_total_mensal = despesas_fixas + (custo_insumos_veiculo * producao_mensal_real)
    lucro_mensal = receita_mensal - custo_total_mensal
    lucro_anual = lucro_mensal * meses_ano
    situacao = "PREJUÍZO" if lucro_mensal < 0 else "LUCRO"

    # Ponto de equilíbrio (veículos/mês) = despesas fixas / margem de contribuição unitária
    margem_contribuicao = preco_venda - custo_insumos_veiculo
    if margem_contribuicao <= 0:
        raise ZeroDivisionError(
            "A margem de contribuição (preço de venda - insumos) é menor ou igual a zero."
        )
    ponto_equilibrio_exato = despesas_fixas / margem_contribuicao
    ponto_equilibrio = math.ceil(ponto_equilibrio_exato)

    return {
        "despesas": dict(despesas),
        "despesas_fixas": despesas_fixas,
        "custo_insumos_veiculo": float(custo_insumos_veiculo),
        "origem_insumos": origem_insumos,
        "producao_mensal_real": float(producao_mensal_real),
        "origem_producao": origem_producao,
        "capacidade_ideal_mes": capacidade_ideal,
        "margem_lucro": MARGEM_LUCRO,
        "custo_unit_ideal": custo_unit_ideal,
        "preco_venda": preco_venda,
        "custo_unit_real": custo_unit_real,
        "diferenca_custo_unit": diferenca_custo_unit,
        "receita_mensal": receita_mensal,
        "custo_total_mensal": custo_total_mensal,
        "lucro_mensal": lucro_mensal,
        "lucro_anual": lucro_anual,
        "situacao": situacao,
        "margem_contribuicao": margem_contribuicao,
        "ponto_equilibrio_exato": ponto_equilibrio_exato,
        "ponto_equilibrio": ponto_equilibrio,
    }


def exibir_resultados(resultado):
    """Exibe no terminal o resumo financeiro formatado com valores monetários."""
    desp = resultado["despesas"]
    print("\n" + "=" * 65)
    print("CARANGOS S/A - RESUMO FINANCEIRO MENSAL E ANUAL")
    print("=" * 65)
    print(f"Água:                          {formatar_moeda(desp['agua'])}")
    print(f"Luz:                           {formatar_moeda(desp['luz'])}")
    print(f"Salários:                      {formatar_moeda(desp['salarios'])}")
    print(f"Impostos:                      {formatar_moeda(desp['impostos'])}")
    print(f"Total de despesas fixas:       {formatar_moeda(resultado['despesas_fixas'])}")
    print("-" * 65)
    print(
        f"Custo insumos/veículo:         {formatar_moeda(resultado['custo_insumos_veiculo'])} "
        f"({resultado['origem_insumos']})"
    )
    print(
        f"Custo unitário ideal ({int(resultado['capacidade_ideal_mes'])}/mês): "
        f"{formatar_moeda(resultado['custo_unit_ideal'])}"
    )
    print(
        f"Preço de venda (+{formatar_percentual(resultado['margem_lucro'])}):      "
        f"{formatar_moeda(resultado['preco_venda'])}"
    )
    print(
        f"Produção mensal real:          {formatar_numero(resultado['producao_mensal_real'])} veículos/mês "
        f"({resultado['origem_producao']})"
    )
    print(f"Custo unitário real:           {formatar_moeda(resultado['custo_unit_real'])}")

    dif = resultado["diferenca_custo_unit"]
    if dif > 0:
        print(
            f"Impacto da ociosidade/veículo: +{formatar_moeda(dif)} "
            "(mais caro por produzir abaixo da capacidade ideal)"
        )
    elif dif < 0:
        print(
            f"Impacto da escala/veículo:     {formatar_moeda(dif)} "
            "(mais barato por produzir acima da capacidade ideal)"
        )
    else:
        print("Impacto da ociosidade/veículo: R$ 0,00 (produção na capacidade ideal)")

    print("-" * 65)
    print(f"Receita mensal:                {formatar_moeda(resultado['receita_mensal'])}")
    print(f"Custo total mensal:            {formatar_moeda(resultado['custo_total_mensal'])}")
    print(f"Lucro bruto mensal:            {formatar_moeda(resultado['lucro_mensal'])}")
    print(f"Lucro bruto anual:             {formatar_moeda(resultado['lucro_anual'])}")
    print(f"Situação operacional:          {resultado['situacao']}")
    print(
        f"Ponto de equilíbrio:           {formatar_numero(resultado['ponto_equilibrio_exato'])} "
        f"-> {resultado['ponto_equilibrio']} veículos/mês"
    )
    print("=" * 65)


def gerar_relatorio_financeiro(dados, formato):
    """Monta as seções do relatório financeiro e salva em TXT ou JSON via modelo."""
    cabecalho = relatorio_modelo.criar_cabecalho(
        modulo="financeiro",
        titulo="Análise Financeira Mensal e Anual",
        autores=AUTORES,
    )

    desp = dados["despesas"]
    secoes = [
        {
            "titulo": "[1] DESPESAS FIXAS MENSAIS",
            "linhas": [
                f"Água: {formatar_moeda(desp['agua'])}",
                f"Luz: {formatar_moeda(desp['luz'])}",
                f"Salários: {formatar_moeda(desp['salarios'])}",
                f"Impostos: {formatar_moeda(desp['impostos'])}",
                f"Total de despesas fixas: {formatar_moeda(dados['despesas_fixas'])}",
            ],
        },
        {
            "titulo": "[2] CUSTO UNITÁRIO E PREÇO DE VENDA",
            "linhas": [
                f"Custo de insumos por veículo: {formatar_moeda(dados['custo_insumos_veiculo'])} ({dados['origem_insumos']})",
                f"Custo unitário ideal ({int(dados['capacidade_ideal_mes'])} veículos/mês): {formatar_moeda(dados['custo_unit_ideal'])}",
                f"Preço de venda (+{formatar_percentual(dados['margem_lucro'])}): {formatar_moeda(dados['preco_venda'])}",
                f"Produção mensal real: {formatar_numero(dados['producao_mensal_real'])} veículos/mês ({dados['origem_producao']})",
                f"Custo unitário real: {formatar_moeda(dados['custo_unit_real'])}",
                f"Diferença (real - ideal): {formatar_moeda(dados['diferenca_custo_unit'])} por veículo",
            ],
        },
        {
            "titulo": "[3] RESULTADO MENSAL, ANUAL E PONTO DE EQUILÍBRIO",
            "linhas": [
                f"Receita mensal: {formatar_moeda(dados['receita_mensal'])}",
                f"Custo total mensal: {formatar_moeda(dados['custo_total_mensal'])}",
                f"Lucro bruto mensal: {formatar_moeda(dados['lucro_mensal'])}",
                f"Lucro bruto anual: {formatar_moeda(dados['lucro_anual'])}",
                f"Situação: {dados['situacao']}",
                f"Ponto de equilíbrio: {formatar_numero(dados['ponto_equilibrio_exato'])} -> {dados['ponto_equilibrio']} veículos/mês",
            ],
        },
    ]

    resumo = {
        "despesas_fixas": round(dados["despesas_fixas"], 2),
        "custo_unit_ideal": round(dados["custo_unit_ideal"], 2),
        "preco_venda": round(dados["preco_venda"], 2),
        "custo_unit_real": round(dados["custo_unit_real"], 2),
        "receita_mensal": round(dados["receita_mensal"], 2),
        "custo_total_mensal": round(dados["custo_total_mensal"], 2),
        "lucro_mensal": round(dados["lucro_mensal"], 2),
        "lucro_anual": round(dados["lucro_anual"], 2),
        "situacao": dados["situacao"],
        "ponto_equilibrio": dados["ponto_equilibrio"],
    }

    return relatorio_modelo.salvar_relatorio(cabecalho, secoes, dados, resumo, formato)


def executar(dados_sistema=None):
    """Executa o menu interativo do Módulo 3 e retorna dados_sistema atualizado."""
    if not isinstance(dados_sistema, dict):
        dados_sistema = {}
    else:
        dados_sistema = dict(dados_sistema)

    resultado = dados_sistema.get("financeiro")

    while True:
        print("\n========== MÓDULO 3: FINANCEIRO ==========")
        print("1 - Cadastrar despesas e calcular indicadores financeiros")
        print("2 - Exibir resultado financeiro")
        print("3 - Gerar relatório (1-TXT / 2-JSON)")
        print("0 - Voltar ao menu principal")

        opcao = utils.ler_opcao("Escolha uma opção: ", ["1", "2", "3", "0"])

        if opcao == "1":
            try:
                despesas = cadastrar_despesas_fixas()
                custo_insumos, origem_insumos = obter_custo_insumos(dados_sistema)
                producao_real, origem_producao = obter_producao_mensal_real(dados_sistema)
                resultado = calcular_financeiro(
                    despesas,
                    custo_insumos,
                    producao_real,
                    origem_insumos=origem_insumos,
                    origem_producao=origem_producao,
                )
            except ZeroDivisionError as erro:
                print(f"Erro de cálculo: {erro} Informe uma produção maior que zero.")
            except ValueError as erro:
                print(f"Regra de negócio violada: {erro}")
            else:
                dados_sistema["financeiro"] = resultado
                exibir_resultados(resultado)
            finally:
                print("Retornando ao menu do Módulo 3...")

        elif opcao == "2":
            if resultado is None:
                print("Nenhum cálculo realizado ainda. Escolha a opção 1 primeiro.")
            else:
                exibir_resultados(resultado)

        elif opcao == "3":
            if resultado is None:
                print("Nenhum cálculo realizado ainda. Calcule os indicadores antes de gerar o relatório.")
                continue
            escolha_fmt = utils.ler_opcao("Formato do relatório (1-TXT / 2-JSON): ", ["1", "2"])
            formato = "txt" if escolha_fmt == "1" else "json"
            try:
                caminho = gerar_relatorio_financeiro(resultado, formato)
            except (ValueError, OSError, PermissionError) as erro:
                print(f"Não foi possível gerar o relatório: {erro}")
            else:
                print(f"Relatório salvo com sucesso em: {caminho}")
            finally:
                print("Retornando ao menu do Módulo 3...")

        elif opcao == "0":
            return dados_sistema


if __name__ == "__main__":
    try:
        executar({})
    except KeyboardInterrupt:
        print("\nExecução do Módulo 3 interrompida pelo usuário.")