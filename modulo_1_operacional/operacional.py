# Alunos: Airane Dias, Virna Anjos e Rebeca Tamara | Turma: 105039 - Desenvolvimento de Sistemas | Data: 17/12/2026
"""Módulo 1 - controle da produção real."""
import config, utils, relatorio_modelo

TURNOS={"manha":config.CAPACIDADE_MANHA,"tarde":config.CAPACIDADE_TARDE,"noite":config.CAPACIDADE_NOITE}
DIAS=["Seg","Ter","Qua","Qui","Sex","Sab"]

def cadastrar_producao():
    """Registra seis dias para cada turno, validando os valores."""
    dados={t:[] for t in TURNOS}
    for turno,capacidade in TURNOS.items():
        print(f"\nTurno {turno.upper()} (capacidade {capacidade}/dia)")
        for dia in DIAS:
            while True:
                qtd=utils.ler_inteiro(f"{dia}: ",0)
                if qtd>capacidade:
                    print(f"Aviso: acima da capacidade diária ({capacidade}).")
                    if utils.ler_opcao("Confirmar? (S/N): ",["S","N","s","n"]).upper()=="N":
                        print("Lançamento cancelado. Digite novamente."); continue
                dados[turno].append(qtd); break
    return dados

def classificar_eficiencia(valor):
    """Classifica a eficiência em Excelente, Adequada ou Abaixo da meta."""
    if valor>=config.EFICIENCIA_EXCELENTE: return "Excelente"
    if valor>=config.EFICIENCIA_ADEQUADA: return "Adequada"
    return "Abaixo da meta"

def calcular_producao(producao):
    """Calcula totais, médias, projeções, diferenças e eficiências."""
    r={}; total_sem=total_mes=total_ideal=0.0
    for turno,cap in TURNOS.items():
        vals=producao[turno]; total=sum(vals); media=total/config.DIAS_SEMANA
        mes=media*config.DIAS_MES_OPERACAO; ideal=cap*config.DIAS_MES_OPERACAO
        ef=mes/ideal*100 if ideal else 0.0
        r[turno]={"lancamentos":vals,"total_semanal":total,"media_diaria":media,
          "projecao_mensal":mes,"projecao_anual":mes*config.MESES_ANO,
          "capacidade_ideal_mensal":ideal,"diferenca_mensal":ideal-mes,
          "eficiencia_percentual":ef,"classificacao":classificar_eficiencia(ef)}
        total_sem+=total; total_mes+=mes; total_ideal+=ideal
    media=total_sem/config.DIAS_SEMANA; ef=total_mes/total_ideal*100 if total_ideal else 0
    r["geral"]={"total_semanal":total_sem,"media_diaria":media,"projecao_mensal":total_mes,
      "projecao_anual":total_mes*config.MESES_ANO,"capacidade_ideal_mensal":total_ideal,
      "diferenca_mensal":total_ideal-total_mes,"eficiencia_percentual":ef,
      "classificacao":classificar_eficiencia(ef)}
    r["simulacao"]={"dois_turnos_mes":config.CAPACIDADE_IDEAL_2_TURNOS_MES,
      "tres_turnos_mes":config.CAPACIDADE_IDEAL_3_TURNOS_MES,
      "ganho_terceiro_turno":config.CAPACIDADE_IDEAL_3_TURNOS_MES-config.CAPACIDADE_IDEAL_2_TURNOS_MES,
      "ganho_percentual":config.GANHO_TERCEIRO_TURNO*100}
    return r

def exibir_resultados(r):
    """Exibe produção, projeções, eficiência e simulação."""
    print("\nTURNO | SEG TER QUA QUI SEX SAB | TOTAL | MEDIA/DIA | PROJ.MES | IDEAL | EFICIENCIA")
    for t in TURNOS:
        i=r[t]
        print(f'{t.title():6} | {" ".join(map(str,i["lancamentos"])):17} | {i["total_semanal"]:5} | {i["media_diaria"]:9.2f} | {i["projecao_mensal"]:8.2f} | {i["capacidade_ideal_mensal"]:5.0f} | {i["eficiencia_percentual"]:6.2f}% {i["classificacao"]}')
    g=r["geral"]; s=r["simulacao"]
    print(f'GERAL: total {g["total_semanal"]:.0f}; média/dia {g["media_diaria"]:.2f}; mês {g["projecao_mensal"]:.2f}; ano {g["projecao_anual"]:.2f}')
    print(f'Ideal mês {g["capacidade_ideal_mensal"]:.2f}; diferença {g["diferenca_mensal"]:.2f}; eficiência {g["eficiencia_percentual"]:.2f}% - {g["classificacao"]}')
    print(f'Simulação: 2 turnos={s["dois_turnos_mes"]}; 3 turnos={s["tres_turnos_mes"]}; ganho={s["ganho_terceiro_turno"]} (+{s["ganho_percentual"]:.0f}%).')

def gerar_relatorio_operacional(dados,formato):
    """Prepara o conteúdo e chama o gravador único de relatórios."""
    cab=relatorio_modelo.criar_cabecalho("operacional","Produção semanal",["[NOMES DOS ALUNOS]"])
    linhas=["Turno | Seg | Ter | Qua | Qui | Sex | Sáb | Total | Média/dia | Proj.mês | Ideal | Eficiência"]
    for t in TURNOS:
        i=dados[t]
        linhas.append(f'{t.title()} | {" | ".join(map(str,i["lancamentos"]))} | {i["total_semanal"]} | {i["media_diaria"]:.2f} | {i["projecao_mensal"]:.2f} | {i["capacidade_ideal_mensal"]:.0f} | {i["eficiencia_percentual"]:.2f}% {i["classificacao"]}')
    g=dados["geral"]; s=dados["simulacao"]
    linhas.append(f'Geral | total {g["total_semanal"]} | média {g["media_diaria"]:.2f} | mês {g["projecao_mensal"]:.2f} | ano {g["projecao_anual"]:.2f} | ideal {g["capacidade_ideal_mensal"]:.2f} | diferença {g["diferenca_mensal"]:.2f} | {g["eficiencia_percentual"]:.2f}% {g["classificacao"]}')
    linhas.append(f'Simulação 2x3: {s["dois_turnos_mes"]} x {s["tres_turnos_mes"]}; ganho {s["ganho_terceiro_turno"]} veículos/mês (+{s["ganho_percentual"]:.0f}%).')
    resumo={"producao_diaria_media":g["media_diaria"],"producao_mensal_real":g["projecao_mensal"],"eficiencia_percentual":g["eficiencia_percentual"]}
    return relatorio_modelo.salvar_relatorio(cab,[{"titulo":"PRODUÇÃO REAL X CAPACIDADE IDEAL","linhas":linhas}],dados,resumo,formato)

def executar(dados_sistema=None):
    """Executa o menu e retorna média diária e projeção mensal real."""
    producao=resultado=None
    while True:
        try:
            print("\n=== MÓDULO 1 - OPERACIONAL ===")
            op=utils.ler_opcao("1-Cadastrar 2-Exibir 3-Relatório 0-Voltar: ",[0,1,2,3])
            if op=="1":
                producao=cadastrar_producao(); resultado=calcular_producao(producao); exibir_resultados(resultado)
            elif op=="2":
                if producao is None: print("Cadastre a produção primeiro.")
                else: resultado=calcular_producao(producao); exibir_resultados(resultado)
            elif op=="3":
                if producao is None: print("Cadastre a produção primeiro."); continue
                resultado=calcular_producao(producao)
                formato="txt" if utils.ler_opcao("Relatório 1-TXT / 2-JSON: ",[1,2])=="1" else "json"
                caminho=gerar_relatorio_operacional(resultado,formato)
                if caminho: print("Relatório salvo:",caminho)
            else:
                if resultado is None: return dados_sistema or {}
                g=resultado["geral"]
                return {"producao_diaria_media":g["media_diaria"],"producao_mensal_real":g["projecao_mensal"],"producao_operacional":resultado}
        except (ValueError,KeyError,IndexError,OSError) as erro:
            print(f"Erro: {erro}. Verifique os dados e tente novamente.")
        finally: print("Retornando ao menu operacional...")

if __name__=="__main__":
    try: print(executar({}))
    except KeyboardInterrupt: print("\nOperação cancelada pelo usuário.")
