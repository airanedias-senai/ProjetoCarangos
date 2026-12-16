# Alunos: Airane Dias, Virna Anjos e Rebeca Tamara | Turma: 105039 - Desenvolvimento de Sistemas | Data: 17/12/2026
"""Programa principal que integra os Módulos 1 e 2."""

from modulo_1_operacional import operacional
from modulo_2_estoque import estoque


def main():
    dados_sistema = {}

    while True:
        print("\\n========== Carangos S/A ==========")
        print("1 - Módulo 1: Operacional")
        print("2 - Módulo 2: Estoque")
        print("3 - Executar Módulo 1 e depois Módulo 2")
        print("0 - Encerrar")
        opcao = input("Escolha uma opção: ").strip()

        try:
            if opcao == "1":
                dados_sistema = operacional.executar(dados_sistema)
            elif opcao == "2":
                dados_sistema = estoque.executar(dados_sistema)
            elif opcao == "3":
                dados_sistema = operacional.executar(dados_sistema)
                dados_sistema = estoque.executar(dados_sistema)
            elif opcao == "0":
                print("Sistema encerrado.")
                break
            else:
                print("Opção inválida.")
        except (ValueError, KeyError, IndexError, OSError) as erro:
            print(f"Não foi possível concluir a operação: {erro}")
        except KeyboardInterrupt:
            print("\\nOperação interrompida. Voltando ao menu principal.")


if __name__ == "__main__":
    main()
