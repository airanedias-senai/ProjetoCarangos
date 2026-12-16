# Alunos: Airane Dias, Virna Anjos e Rebeca Tamara | Turma: 105039 - Desenvolvimento de Sistemas | Data: 17/12/2026
"""Configurações compartilhadas pelos Módulos 1 e 2 da Carangos S/A."""

# Operação da fábrica
DIAS_SEMANA = 6
DIAS_MES_OPERACAO = 25
DIAS_SEMANA_OPERACAO = DIAS_SEMANA
MESES_ANO = 12

# Capacidades diárias por turno.
# 250 veículos/mês em cada um dos dois primeiros turnos,
# e 40% de acréscimo para o terceiro turno.
CAPACIDADE_MANHA = 250 / DIAS_MES_OPERACAO
CAPACIDADE_TARDE = 250 / DIAS_MES_OPERACAO
CAPACIDADE_NOITE = (250 + 250) * 0.40 / DIAS_MES_OPERACAO

CAPACIDADE_IDEAL_2_TURNOS_MES = 500
CAPACIDADE_IDEAL_3_TURNOS_MES = 700
GANHO_TERCEIRO_TURNO = 0.40
CAPACIDADE_IDEAL_DIA = (
    CAPACIDADE_IDEAL_3_TURNOS_MES / DIAS_MES_OPERACAO
)

# Critérios de classificação de eficiência
EFICIENCIA_EXCELENTE = 95
EFICIENCIA_ADEQUADA = 85

# Estoque: sinalizar reposição quando a cobertura for menor que uma semana.
DIAS_REPOR_ESTOQUE = 6
