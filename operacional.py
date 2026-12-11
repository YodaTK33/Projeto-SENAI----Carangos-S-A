
import time

import utils

import interfaces

import config   

producao_manha = []

producao_tarde = []

producao_noite = []

def operacional():

    print()
    interfaces.titulo_x100("Operacional")
    print()

    print()
    interfaces.titulo_x100("Produção real dos veículos")
    print()


    #Obtendo dados do usuário
    for i in range(6):

        print()
        producao_real_manha = utils.obter_producao_manha_e_tarde("Produção pela manhã: ")

        producao_manha.append(producao_real_manha)

        print()
        producao_real_tarde = utils.obter_producao_manha_e_tarde("Produção pela tarde: ")

        producao_tarde.append(producao_real_tarde)

        print()
        producao_real_noite = utils.obter_producao_noite("Produção pela noite: ")


        producao_noite.append(producao_real_noite)

    #Processando os dados

    #Carros produzidos na semana
    total_semanal = sum(producao_manha) + sum(producao_tarde) + sum(producao_noite)

    media_diaria = total_semanal / 6

    media_diaria_manha = producao_manha / len(producao_manha)

    media_diaria_tarde = producao_tarde / len(producao_tarde)

    media_diaria_noite = producao_noite / len(producao_noite)

    projecao_mensal = media_diaria * 25

    projecao_anual = projecao_mensal * 12

    with open("relatorio.txt", "w", encoding="utf-8") as arquivo:
        arquivo.write("==============Relatório do Operacional===============")
        arquivo.write("-"*90)
        arquivo.write(f"|  Turno  |   Seg   |   Ter   |   Qua   |   Qui   |   Sex   |   Sab   |  Total | Média/dia | Proj.mês | Ideal mês |Eficiência|")
        arquivo.write(f"|         |         |         |         |         |         |         |        |           |          |           |          |")


operacional()