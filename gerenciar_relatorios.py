
import interfaces

import utils

import time


def apagar_relatorios():

    interfaces.caixa_4op("Escolha o setor", "1- Operacional", "2- Estoque", "3- Financeiro", "4- Rh")

    print()
    print("Digite 0 para sair")
    print()
    escolha = utils.opcoes_de_escolha("Escolha: ", 4, 0)

    match escolha:

        case 0:
            return

        case 1:
            interfaces.caixa_2op("1- relatorio.operacional.txt", "2- relatorio_operacional.json")

            apagar = utils.opcoes_de_escolha("Escolha: ", 2, 1)

            match apagar:

                case 1:
                    with open("relatorio_operacional.txt", "w", encoding="utf-8") as arquivo:
                        pass

                case 2:
                    with open("relatorio_operacional.json", "w", encoding="utf-8") as arquivo:
                        pass

        case 2:
            pass

        case 3:
            pass

        case 4:

            interfaces.caixa_3op("1- relatorio_rh.txt", "2- relatorio_rh.json", "3- funcionarios_rh.txt")

            apagar = utils.opcoes_de_escolha("Escolha: ", 3, 1)
            match apagar:

                case 1:
                    with open("relatorio_rh.txt", "w", encoding="utf-8") as arquivo:
                        pass

                case 2:
                    with open("relatorio_rh.json", "w", encoding="utf-8") as arquivo:
                        pass

                case 3:
                    with open("funcionarios_rh.txt", "w", encoding="utf-8") as arquivo:
                        pass

