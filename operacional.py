
import time

import utils

import interfaces

import config   

import json

dias_da_semana = ["Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado"]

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

    #===============Cadastrando usuário=============#
    
    usuario = utils.registro_ou_login()

    data = utils.obter_data()

    horario = utils.obter_hora()

    #Obtendo dados do usuário
    for i in dias_da_semana:

        print()
        print(i)
        producao_real_manha = utils.obter_producao_manha_e_tarde("Produção pela manhã: ")

        producao_manha.append(producao_real_manha)

        print()
        producao_real_tarde = utils.obter_producao_manha_e_tarde("Produção pela tarde: ")

        producao_tarde.append(producao_real_tarde)

        print()
        producao_real_noite = utils.obter_producao_noite("Produção pela noite: ")


        producao_noite.append(producao_real_noite)


    #======================================Processando os dados===================================

    total_semanal_manha = sum(producao_manha)

    total_semanal_tarde = sum(producao_tarde)

    total_semanal_noite = sum(producao_noite)

    #Carros produzidos na semana
    total_semanal = total_semanal_manha + total_semanal_tarde + total_semanal_noite

    media_diaria = total_semanal / 6

    media_diaria_manha = total_semanal_manha / len(producao_manha)

    media_diaria_tarde = total_semanal_tarde / len(producao_tarde)

    media_diaria_noite = total_semanal_noite / len(producao_noite)

    proj_mensal_manha = media_diaria_manha * 25

    proj_mensal_tarde = media_diaria_tarde * 25

    proj_mensal_noite = media_diaria_noite * 25

    projecao_mensal = media_diaria * 25

    projecao_anual = projecao_mensal * 12

    eficiencia_manha = proj_mensal_manha / config.CAPACIDADE_MENSAL_PADRAO * 100

    eficiencia_tarde = proj_mensal_tarde / config.CAPACIDADE_MENSAL_PADRAO * 100

    eficiencia_noite = proj_mensal_noite / config.CAPACIDADE_MENSAL_NOITE * 100

    eficiencia_total = projecao_mensal / config.CAPACIDADE_TOTAL_MENSAL * 100

    eficiencia_str_manha = utils.eficiencia_string(eficiencia_manha)

    eficiencia_str_tarde = utils.eficiencia_string(eficiencia_tarde)

    eficiencia_str_noite = utils.eficiencia_string(eficiencia_noite)

    eficiencia_str_total = utils.eficiencia_string(eficiencia_total)


    #=========================================Jogando os dados na interface===================================

    interfaces.relatorio_operacional("relatorio_operacional.txt", 
                                     
                                     producao_manha, producao_tarde, producao_noite, 

                                     eficiencia_manha, eficiencia_tarde, 

                                     eficiencia_noite, eficiencia_total, eficiencia_str_manha, 

                                     eficiencia_str_tarde, eficiencia_str_noite, eficiencia_str_total,
                                     
                                     total_semanal_manha, media_diaria_manha, proj_mensal_manha,

                                     proj_mensal_tarde, total_semanal_tarde, total_semanal_noite,

                                     media_diaria_tarde, media_diaria_noite, proj_mensal_noite,
                                     
                                      total_semanal, media_diaria, projecao_mensal)


    #===========================================Dicionário para o json=============================================

    relatorio = {

        "Empresa":"Carangos S/A",
        "Módulo":"Operacional",
        "Título":"Produção e Eficiência",
         "Data":f"{data} {horario}",
         "Autores":[usuario],
         "dados":{"manha":producao_manha, "tarde":producao_tarde, "noite":producao_noite},
         "resumo":{"total_semanal":total_semanal, "projecao_mensal":projecao_mensal, "eficiencia":eficiencia_total}
     }

    # #==============================================================================================================

    with open("relatorio_operacional.json", "w", encoding="utf-8") as arquivo:
        json.dump(relatorio, arquivo, indent=4, ensure_ascii=False)

    #==============================================================================================================

    # with open("relatorio.txt", "w", encoding="utf-8") as arquivo:
    #     arquivo.write("="*52)
    #     arquivo.write("Relatório Operacional")
    #     arquivo.write("="*53)
    #     arquivo.write(f"\n|{"|":>125}")
    #     arquivo.write(f"\n|{"|":>125}")
    #     arquivo.write(f"\n|{"|":>125}\n")
    #     arquivo.write(" ")
    #     arquivo.write("-"*124)
    #     arquivo.write(" ")
    #     arquivo.write(f"\n|         |         |         |         |         |         |         |        |           |          |           |          |\n")
    #     arquivo.write(f"|  Turno  |   Seg   |   Ter   |   Qua   |   Qui   |   Sex   |   Sab   |  Total | Média/dia | Proj.mês | Ideal mês |Eficiência|\n")
    #     arquivo.write(f"|         |         |         |         |         |         |         |        |           |          |           |          |\n")
    #     arquivo.write(" ")
    #     arquivo.write("-"*124)
    #     arquivo.write(f"\n|         |         |         |         |         |         |         |        |           |          |           |{f"{round(eficiencia_manha, 2)}%":^10}|\n")
    #     arquivo.write(f"|  Manhã  |{round(producao_manha[0], 2):^9}|{round(producao_manha[1], 2):^9}|{round(producao_manha[2], 2):^9}|{round(producao_manha[3], 2):^9}|{round(producao_manha[4], 2):^9}|{round(producao_manha[5], 2):^9}|{round(total_semanal_manha, 2):^8}|{round(media_diaria_manha, 2):^11}|{round(proj_mensal_manha, 2):^10}|{config.CAPACIDADE_MENSAL_PADRAO:^11}|{"":^10}|\n")
    #     arquivo.write(f"|         |         |         |         |         |         |         |        |           |          |           |{eficiencia_str_manha:^10}|\n")
    #     arquivo.write(" ")
    #     arquivo.write("-"*124)
    #     arquivo.write(f"\n|         |         |         |         |         |         |         |        |           |          |           |{f"{round(eficiencia_tarde, 2)}%":^10}|\n")
    #     arquivo.write(f"|  Tarde  |{round(producao_tarde[0], 2):^9}|{round(producao_tarde[1], 2):^9}|{round(producao_tarde[2], 2):^9}|{round(producao_tarde[3], 2):^9}|{round(producao_tarde[4], 2):^9}|{round(producao_tarde[5], 2):^9}|{round(total_semanal_tarde, 2):^8}|{round(media_diaria_tarde, 2):^11}|{round(proj_mensal_tarde, 2):^10}|{config.CAPACIDADE_MENSAL_PADRAO:^11}|{"":^10}|\n")
    #     arquivo.write(f"|         |         |         |         |         |         |         |        |           |          |           |{eficiencia_tarde:^10}|\n")
    #     arquivo.write(" ")
    #     arquivo.write("-"*124)
    #     arquivo.write(f"\n|         |         |         |         |         |         |         |        |           |          |           |{f"{round(eficiencia_noite, 2)}%":^10}|\n")
    #     arquivo.write(f"|  Noite  |{round(producao_noite[0], 2):^9}|{round(producao_noite[1], 2):^9}|{round(producao_noite[2], 2):^9}|{round(producao_noite[3], 2):^9}|{round(producao_noite[4], 2):^9}|{round(producao_noite[5], 2):^9}|{round(total_semanal_noite, 2):^8}|{round(media_diaria_noite, 2):^11}|{round(proj_mensal_noite, 2):^10}|{config.CAPACIDADE_MENSAL_NOITE:^11}|{"":^10}|\n")
    #     arquivo.write(f"|         |         |         |         |         |         |         |        |           |          |           |{eficiencia_noite:^10}|\n")
    #     arquivo.write(" ")
    #     arquivo.write("-"*124)
    #     arquivo.write(f"\n|         |         |         |         |         |         |         |        |           |          |           |{f"{round(eficiencia_total, 2)}%":^10}|\n")
    #     arquivo.write(f"|  Geral  |{"":^9}|{"":^9}|{"":^9}|{"":^9}|{"":^9}|{"":^9}|{round(total_semanal, 2):^8}|{round(media_diaria, 2):^11}|{round(projecao_mensal, 2):^10}|{config.CAPACIDADE_TOTAL_MENSAL:^11}|{"":^10}|\n")
    #     arquivo.write(f"|         |         |         |         |         |         |         |        |           |          |           |{eficiencia_total:^10}|\n")
