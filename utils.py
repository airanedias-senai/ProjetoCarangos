# Alunos: Virna Anjos, Airane Dias, Rebeca Tamara | Turma: 105039 | Data: 17/12/2026
"""Funções de entrada e validação utilizadas pelos dois módulos."""

from datetime import datetime, date


def ler_opcao(mensagem, opcoes):
    """Retorna a opção como texto, mesmo quando opcoes contém números."""
    permitidas = [str(opcao) for opcao in opcoes]
    while True:
        valor = input(mensagem).strip()
        if valor in permitidas:
            return valor
        print("Opção inválida. Escolha: " + ", ".join(permitidas))


def ler_inteiro(mensagem, minimo=None, maximo=None):
    """Lê um número inteiro e verifica os limites opcionais."""
    while True:
        try:
            valor = int(input(mensagem).strip())
            if minimo is not None and valor < minimo:
                print(f"Digite um número maior ou igual a {minimo}.")
                continue
            if maximo is not None and valor > maximo:
                print(f"Digite um número menor ou igual a {maximo}.")
                continue
            return valor
        except ValueError:
            print("Entrada inválida. Digite um número inteiro.")


def ler_float(mensagem, minimo=None, estritamente_maior=False):
    """Lê um número decimal, aceitando vírgula como separador."""
    while True:
        try:
            valor = float(input(mensagem).strip().replace(",", "."))
            if minimo is not None:
                if estritamente_maior and valor <= minimo:
                    print(f"Digite um valor maior que {minimo}.")
                    continue
                if not estritamente_maior and valor < minimo:
                    print(f"Digite um valor maior ou igual a {minimo}.")
                    continue
            return valor
        except ValueError:
            print("Entrada inválida. Digite um número válido.")


def ler_texto(mensagem):
    """Lê um texto obrigatório."""
    while True:
        valor = input(mensagem).strip()
        if valor:
            return valor
        print("Este campo não pode ficar vazio.")


def ler_data(mensagem):
    """Valida uma data no formato DD/MM/AAAA e impede datas futuras."""
    while True:
        try:
            valor = datetime.strptime(input(mensagem).strip(), "%d/%m/%Y").date()
            if valor > date.today():
                print("A data não pode ser futura.")
                continue
            return valor.strftime("%d/%m/%Y")
        except ValueError:
            print("Data inválida. Use o formato DD/MM/AAAA.")
