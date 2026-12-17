
import time

import config

def imprimir_lento(texto, velocidade=0.0000001):
    for i in texto:
        print(i, end="", flush=True)
        time.sleep(velocidade)
    print()


def titulo(titulo):
    imprimir_lento(" " + "-"*81)
    imprimir_lento(fr"|\{"/":>80}{"|":>}")
    imprimir_lento(fr"| \{"_"*77}/{"|":>2}")
    imprimir_lento(f"|{"-"*77:>79}{"|":>3}")
    
    imprimir_lento(f"|{"Λ":>3}{"Λ":>76}{"|":>3}")
    
    imprimir_lento(fr"|{"/":>2}{"\\":>2}{"/":>74}{"\\":>2}{"|":>2}")
    
    imprimir_lento(fr"|< +{">":>2}{titulo:^71}< +{">":>2}|")
    
    imprimir_lento(fr"| \{"/":>2}{"\\":>74}{"/":>2}{"|":>2}")
    
    imprimir_lento(f"|{"V":>3}{"V":>76}{"|":>3}")
    
    imprimir_lento(f"|{"-"*77:>79}{"|":>3}")
    imprimir_lento(f"| /{"\u203e"*77}\{"|":>2}")
    imprimir_lento(fr"|/{"\\":>80}|")
    imprimir_lento(" " + "-"*81)


#  ---------------------------------------------------------------------------------
# |\                                                                               /|
# | \_____________________________________________________________________________/ |
# |  -----------------------------------------------------------------------------  |
# |  Λ                                                                           Λ  |
# | / \                                                                         / \ |
# |< + >                                titulo                                 < + >|
# | \ /                                                                         \ / |
# |  V                                                                           V  |
# |  -----------------------------------------------------------------------------  |
# | /‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾\ |
# |/                                                                               \|
#  ---------------------------------------------------------------------------------

def titulo_x100(titulo):
    
    imprimir_lento(" "+"-"*100)

    imprimir_lento(fr"|\{"/":>99}{"|":>}")

    imprimir_lento(fr"| \{"_"*96:^96}{"/":>}{"|":>2}")

    imprimir_lento(f"|{"-"*96:>98}{"|":>3}")

    imprimir_lento(f"|{"Λ":>3}{"Λ":>95}{"|":>3}")
       
    imprimir_lento(fr"|{"/":>2}{"\\":>2}{"/":>93}{"\\":>2}{"|":>2}")
       
    imprimir_lento(fr"|< +{">":>2}{titulo:^90}< + >{"|":>}")
       
    imprimir_lento(fr"| \{"/":>2}{"\\":>93}{"/":>2}{"|":>2}")
       
    imprimir_lento(f"|{"V":>3}{"V":>95}{"|":>3}")

    imprimir_lento(f"|{"-"*96:>98}{"|":>3}")

    imprimir_lento(fr"| /{"\u203e"*96:^96}{"\\":>}{"|":>2}")

    imprimir_lento(f"|/{"\\":>99}{"|":>}")
    
    imprimir_lento(" "+"-"*100)
    
#  ----------------------------------------------------------------------------------------------------
# |\                                                                                                  /|
# | \________________________________________________________________________________________________/ |
# |  ------------------------------------------------------------------------------------------------  |
# | /                                                                                                \ |
# |<                                              titulo                                              >|
# | \                                                                                                / |
# |  ------------------------------------------------------------------------------------------------  |
# | /‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾\ |
# |/                                                                                                  \|
#  ----------------------------------------------------------------------------------------------------

def titulo_2op_x100(titulo1, titulo2):
    
    imprimir_lento(" "+"-"*100)

    imprimir_lento(fr"|\{"/":>99}{"|":>}")

    imprimir_lento(fr"| \{"_"*96:^96}{"/":>}{"|":>2}")

    imprimir_lento(f"|{"-"*96:>98}{"|":>3}")

    imprimir_lento(f"|{"/":>2}{"|":>48}{"\\":>49}{"|":>2}")

    imprimir_lento(f"|{"<":>1}{titulo1:^48}{"|"}{titulo2:^49}{">":>}{"|":>}")

    imprimir_lento(f"|{"\\":>2}{"|":>48}{"/":>49}{"|":>2}")

    imprimir_lento(f"|{"-"*96:>98}{"|":>3}")

    imprimir_lento(fr"| /{"\u203e"*96:^96}{"\\":>}{"|":>2}")

    imprimir_lento(f"|/{"\\":>99}{"|":>}")
    
    imprimir_lento(" "+"-"*100)

    
#  ----------------------------------------------------------------------------------------------------
# |\                                                                                                  /|
# | \________________________________________________________________________________________________/ |
# |  ------------------------------------------------------------------------------------------------  |
# | /                                               |                                                \ |
# |<                    titulo1                     |                     titulo2                     >|
# | \                                               |                                                / |
# |  ------------------------------------------------------------------------------------------------  |
# | /‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾\ |
# |/                                                                                                  \|
#  ----------------------------------------------------------------------------------------------------

def caixa_2op(titulo, x1, x2):
    
    imprimir_lento(" "+"-"*62)
    imprimir_lento(f"|{"|":>63}")
    imprimir_lento(f"|{titulo:^62}{"|":>}")
    imprimir_lento(f"|{"|":>63}")
    imprimir_lento(f"|{"-"*62}{"|":>}")
    imprimir_lento(f"|{"|":>31}{"|":>32}")
    imprimir_lento(f"|{"|":>31}{"|":>32}")
    imprimir_lento(f"|{x1:^30}{"|"}{x2:^30}{"|":>2}")
    imprimir_lento(f"|{"|":>31}{"|":>32}")
    imprimir_lento(f"|{"|":>31}{"|":>32}")
    imprimir_lento(" "+"-"*62)


# --------------------------------------------------------------
#|                                                              |
#|                              Oi                              |
#|                                                              |
#|--------------------------------------------------------------|
#|                              |                               |
#|                              |                               |
#|              a               |              b                |
#|                              |                               |
#|                              |                               |
# --------------------------------------------------------------


def caixa_3op(titulo, x1, x2, x3):
    
    imprimir_lento(" "+"-"*62)
    imprimir_lento(f"|{"|":>63}")
    imprimir_lento(f"|{titulo:^62}{"|":>}")
    imprimir_lento(f"|{"|":>63}")
    imprimir_lento(f"|{"-"*62}{"|":>}")
    imprimir_lento(f"|{"|":>21}{"|":>21}{"|":>21}")
    imprimir_lento(f"|{"|":>21}{"|":>21}{"|":>21}")
    imprimir_lento(f"|{x1:^20}{"|"}{x2:^20}{"|"}{x3:^20}{"|":>}")
    imprimir_lento(f"|{"|":>21}{"|":>21}{"|":>21}")
    imprimir_lento(f"|{"|":>21}{"|":>21}{"|":>21}")
    imprimir_lento(" "+"-"*62)


# --------------------------------------------------------------
#|                                                              |
#|                            titulo                            |
#|                                                              |
#|--------------------------------------------------------------|
#|                    |                    |                    |
#|                    |                    |                    |
#|         x1         |         x2         |         x3         |
#|                    |                    |                    |
#|                    |                    |                    |
# --------------------------------------------------------------

def caixa_4op(titulo, x1, x2, x3, x4):
    
    imprimir_lento(" "+"-"*84)
    imprimir_lento(f"|{"|":>85}")
    imprimir_lento(f"|{titulo:^84}{"|":>}")
    imprimir_lento(f"|{"|":>85}")
    imprimir_lento(f"|{"-"*84}{"|":>}")
    imprimir_lento(f"|{"|":>21}{"|":>21}{"|":>21}{"|":>22}")
    imprimir_lento(f"|{"|":>21}{"|":>21}{"|":>21}{"|":>22}")
    imprimir_lento(f"|{x1:^20}{"|"}{x2:^20}{"|"}{x3:^20}{"|"}{x4:^20}{"|":>2}")
    imprimir_lento(f"|{"|":>21}{"|":>21}{"|":>21}{"|":>22}")
    imprimir_lento(f"|{"|":>21}{"|":>21}{"|":>21}{"|":>22}")
    imprimir_lento(" "+"-"*84)


# ------------------------------------------------------------------------------------
#|                                                                                    |
#|                                       titulo                                       |
#|                                                                                    |
#|------------------------------------------------------------------------------------|
#|                    |                    |                    |                     |
#|                    |                    |                    |                     |
#|         x1         |         x2         |         x3         |         x4          |
#|                    |                    |                    |                     |
#|                    |                    |                    |                     |
# ------------------------------------------------------------------------------------

def caixa_5op(titulo, x1, x2, x3, x4, x5):
    
    imprimir_lento(" "+"-"*104)
    imprimir_lento(f"|{"|":>105}")
    imprimir_lento(f"|{titulo:^104}{"|":>}")
    imprimir_lento(f"|{"|":>105}")
    imprimir_lento(f"|{"-"*104}{"|":>}")
    imprimir_lento(f"|{"|":>21}{"|":>21}{"|":>21}{"|":>21}{"|":>21}")
    imprimir_lento(f"|{"|":>21}{"|":>21}{"|":>21}{"|":>21}{"|":>21}")
    imprimir_lento(f"|{x1:^20}{"|"}{x2:^20}{"|"}{x3:^20}{"|"}{x4:^20}{"|"}{x5:^20}{"|":>}")
    imprimir_lento(f"|{"|":>21}{"|":>21}{"|":>21}{"|":>21}{"|":>21}")
    imprimir_lento(f"|{"|":>21}{"|":>21}{"|":>21}{"|":>21}{"|":>21}")
    imprimir_lento(" "+"-"*104)




# --------------------------------------------------------------------------------------------------------
#|                                                                                                        |
#|                                                 titulo                                                 |
#|                                                                                                        |
#|--------------------------------------------------------------------------------------------------------|
#|                    |                    |                    |                    |                    |
#|                    |                    |                    |                    |                    |
#|         x1         |         x2         |         x3         |         x4         |         x5         |
#|                    |                    |                    |                    |                    |
#|                    |                    |                    |                    |                    |
# --------------------------------------------------------------------------------------------------------

def caixa_6op(titulo, x1, x2, x3, x4, x5, x6):
    
    imprimir_lento(" "+"-"*125)
    imprimir_lento(f"|{"|":>126}")

    print(f"|{titulo:^125}{"|":>}")

    imprimir_lento(f"|{"|":>126}")
    imprimir_lento(f"|{"-"*125}{"|":>}")
    imprimir_lento(f"|{"|":>21}{"|":>21}{"|":>21}{"|":>21}{"|":>21}{"|":>21}")
    imprimir_lento(f"|{"|":>21}{"|":>21}{"|":>21}{"|":>21}{"|":>21}{"|":>21}")

    print(f"|{x1:^20}{"|"}{x2:^20}{"|"}{x3:^20}{"|"}{x4:^20}{"|"}{x5:^20}{"|"}{x6:^20}{"|":>}")

    imprimir_lento(f"|{"|":>21}{"|":>21}{"|":>21}{"|":>21}{"|":>21}{"|":>21}")
    imprimir_lento(f"|{"|":>21}{"|":>21}{"|":>21}{"|":>21}{"|":>21}{"|":>21}")
    imprimir_lento(" "+"-"*125)



#  -----------------------------------------------------------------------------------------------------------------------------
# |                                                                                                                             |
# |                                                           titulo                                                            |
# |                                                                                                                             |
# |-----------------------------------------------------------------------------------------------------------------------------|
# |                    |                    |                    |                    |                    |                    |
# |                    |                    |                    |                    |                    |                    |
# |         x1         |         x2         |         x3         |         x4         |         x5         |         x6         |
# |                    |                    |                    |                    |                    |                    |
# |                    |                    |                    |                    |                    |                    |
#  -----------------------------------------------------------------------------------------------------------------------------


def caixa_8op(titulo, x1, x2, x3, x4, x5, x6, x7, x8):
    
    imprimir_lento(" "+"-"*125)
    imprimir_lento(f"|{"|":>126}")

    imprimir_lento(f"|{titulo:^125}{"|":>}")

    imprimir_lento(f"|{"|":>126}")
    imprimir_lento(f"|{"-"*125}{"|":>}")
    imprimir_lento(f"|{"|":>21}{"|":>21}{"|":>21}{"|":>21}{"|":>21}{"|":>21}")
    imprimir_lento(f"|{"|":>21}{"|":>21}{"|":>21}{"|":>21}{"|":>21}{"|":>21}")

    imprimir_lento(f"|{x1:^20}{"|"}{x2:^20}{"|"}{x3:^20}{"|"}{x4:^20}{"|"}{x5:^20}{"|"}{x6:^20}{"|":>}")

    imprimir_lento(f"|{"|":>21}{"|":>21}{"|":>21}{"|":>21}{"|":>21}{"|":>21}")
    imprimir_lento(f"|{"|":>21}{"|":>21}{"|":>21}{"|":>21}{"|":>21}{"|":>21}")
    imprimir_lento(" "+"-"*125)

    imprimir_lento(f"{"|":>39}{"|":>25}{"|":>25}")
    imprimir_lento(f"{"|":>39}{"|":>25}{"|":>25}")
    imprimir_lento(f"{"|":>39}{x7:^24}{"|"}{x8:^24}{"|"}")
    imprimir_lento(f"{"|":>39}{"|":>25}{"|":>25}")
    imprimir_lento(f"{"|":>39}{"|":>25}{"|":>25}")
    imprimir_lento(f"{"-"*24:>63}{"-"*24:>25}")

#  -----------------------------------------------------------------------------------------------------------------------------
# |                                                                                                                             |
# |                                                           titulo                                                            |
# |                                                                                                                             |
# |-----------------------------------------------------------------------------------------------------------------------------|
# |                    |                    |                    |                    |                    |                    |
# |                    |                    |                    |                    |                    |                    |
# |         x1         |         x2         |         x3         |         x4         |         x5         |         x6         |
# |                    |                    |                    |                    |                    |                    |
# |                    |                    |                    |                    |                    |                    |
#  -----------------------------------------------------------------------------------------------------------------------------
#                                       |                        |                        |
#                                       |                        |                        |
#                                       |           x7           |           x8           |
#                                       |                        |                        |
#                                       |                        |                        |
#                                        ------------------------ ------------------------




def caixa_8op_maior(titulo, x1, x2, x3, x4, x5, x6, x7, x8):
    
    imprimir_lento(" "+"-"*175)
    imprimir_lento(f"|{"|":>176}")

    imprimir_lento(f"|{titulo:^175}{"|":>}")

    imprimir_lento(f"|{"|":>176}")
    imprimir_lento(f"|{"-"*175}{"|":>}")
    imprimir_lento(f"|{"|":>29}{"|":>30}{"|":>29}{"|":>29}{"|":>29}{"|":>30}")
    imprimir_lento(f"|{"|":>29}{"|":>30}{"|":>29}{"|":>29}{"|":>29}{"|":>30}")

    imprimir_lento(f"|{x1:^28}{"|"}{x2:^29}{"|"}{x3:^28}{"|"}{x4:^28}{"|"}{x5:^28}{"|"}{x6:^29}{"|":>}")

    imprimir_lento(f"|{"|":>29}{"|":>30}{"|":>29}{"|":>29}{"|":>29}{"|":>30}")
    imprimir_lento(f"|{"|":>29}{"|":>30}{"|":>29}{"|":>29}{"|":>29}{"|":>30}")
    imprimir_lento(" "+"-"*175)

    imprimir_lento(f"{"|":>33}{"|":>55}{"|":>55}")
    imprimir_lento(f"{"|":>33}{"|":>55}{"|":>55}")
    imprimir_lento(f"{"|":>33}{x7:^54}{"|"}{x8:^54}{"|"}")
    imprimir_lento(f"{"|":>33}{"|":>55}{"|":>55}")
    imprimir_lento(f"{"|":>33}{"|":>55}{"|":>55}")
    imprimir_lento(f"{"-"*54:>87}{"-"*54:>55}")



#  -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# |                                                                                                                                                                               |
# |                                                                                    titulo                                                                                     |
# |                                                                                                                                                                               |
# |-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
# |                            |                             |                            |                            |                            |                             |
# |                            |                             |                            |                            |                            |                             |
# |             x1             |             x2              |             x3             |             x4             |             x5             |             x6              |
# |                            |                             |                            |                            |                            |                             |
# |                            |                             |                            |                            |                            |                             |
#  -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
#                                 |                                                      |                                                      |
#                                 |                                                      |                                                      |
#                                 |                          x7                          |                          x8                          |
#                                 |                                                      |                                                      |
#                                 |                                                      |                                                      |
#                                  ------------------------------------------------------ ------------------------------------------------------







def relatorio_rh(nome_relatorio, dicionario, data, horario, usuario):
    with open(nome_relatorio, "w", encoding="utf-8") as arquivo:
        arquivo.write(" ")
        arquivo.write("="*46)
        arquivo.write("Relatório RH")
        arquivo.write("="*47)

        arquivo.write("\n")
        arquivo.write("\n")

        arquivo.write(f"Empresa: Carangos S/A      Data: {data}\n")
        arquivo.write(f"Módulo: Rh      Horário: {horario}\n")
        arquivo.write(f"Título: Cadastro de funcionários      Usuário: {usuario}")

        arquivo.write("\n")
        arquivo.write(f"\n")

        arquivo.write(" ")
        arquivo.write(f"{"-"*102}")

        for nome in dicionario:

            arquivo.write(f"\n|{"Nome:":^10}{nome:^16}{"|":>}{"Endereço:":^3} {dicionario[nome]["endereco"]:<26}{"|"}{"Horas tarbalhadas no mês":^28}: {dicionario[nome]["horas/mes"]:^5}{"|":>4}")

            arquivo.write(f"\n|{"Cpf:":^10}{dicionario[nome]["cpf"]:^16}{"|":>}{"Filhos:":^10}{dicionario[nome]["filhos"]:^3}{"|":>24}{"Salário bruto":^22}{dicionario[nome]["salario"]:^8}{"|":>9}")

            arquivo.write(f"\n|{"Telefone:":^11}({dicionario[nome]["DDD"]:^2}){dicionario[nome]["telefone"]:^11}{"|":>}{"Cargo:":^12}{dicionario[nome]["cargo"]:^24}{"|"}{"Salário liquido":^22}{dicionario[nome]["salario_liquido"]:^4}{"|":>10}")
            arquivo.write(f"\n|{"Imposto INSS:":<11}{dicionario[nome]["desconto_inss"]:<14}{"|"}{"Imposto IRFF:":^14}{dicionario[nome]["desconto_irrf"]}")

            arquivo.write(f"\n")
            arquivo.write(" ")
            arquivo.write(f"{"-"*102}")




def relatorio_operacional(titulo, producao_manha, producao_tarde, producao_noite, eficiencia_manha, eficiencia_tarde, eficiencia_noite, eficiencia_total, eficiencia_str_manha, eficiencia_str_tarde, eficiencia_str_noite, eficiencia_str_total, total_semanal_manha, media_diaria_manha, proj_mensal_manha, proj_mensal_tarde, total_semanal_tarde, total_semanal_noite, media_diaria_tarde, media_diaria_noite, proj_mensal_noite, total_semanal, media_diaria, projecao_mensal, data, horario, usuario):


    with open(titulo, "w", encoding="utf-8") as arquivo:
        arquivo.write("="*56)
        arquivo.write("Relatório Operacional")
        arquivo.write("="*57)
        arquivo.write(f"\n|  Empresa: Carangos S/A      Data: {data}{"|":>89}")
        arquivo.write(f"\n|  Módulo: Rh      Horário: {horario}{"|":>97}")
        arquivo.write(f"\n|  Título: Produção e eficiência      Usuário: {usuario:^12}{"|":>75}\n")
        arquivo.write(" ")
        arquivo.write("-"*132)
        arquivo.write(" ")
        arquivo.write(f"\n|         |         |         |         |         |         |         |        |           |          |           |                  |\n")
        arquivo.write(f"|  Turno  |   Seg   |   Ter   |   Qua   |   Qui   |   Sex   |   Sab   |  Total | Média/dia | Proj.mês |Prod. Ideal|    Eficiência    |\n")
        arquivo.write(f"|         |         |         |         |         |         |         |        |           |          |           |                  |\n")
        arquivo.write(" ")
        arquivo.write("-"*132)
        arquivo.write(f"\n|         |         |         |         |         |         |         |        |           |          |           |{f"{round(eficiencia_manha, 2)}%":^18}|\n")
        arquivo.write(f"|  Manhã  |{round(producao_manha[0], 2):^9}|{round(producao_manha[1], 2):^9}|{round(producao_manha[2], 2):^9}|{round(producao_manha[3], 2):^9}|{round(producao_manha[4], 2):^9}|{round(producao_manha[5], 2):^9}|{round(total_semanal_manha, 2):^8}|{round(media_diaria_manha, 2):^11}|{round(proj_mensal_manha, 2):^10}|{config.CAPACIDADE_MENSAL_PADRAO:^11}|{"":^18}|\n")
        arquivo.write(f"|         |         |         |         |         |         |         |        |           |          |           |{eficiencia_str_manha:^18}|\n")
        arquivo.write(" ")
        arquivo.write("-"*132)
        arquivo.write(f"\n|         |         |         |         |         |         |         |        |           |          |           |{f"{round(eficiencia_tarde, 2)}%":^18}|\n")
        arquivo.write(f"|  Tarde  |{round(producao_tarde[0], 2):^9}|{round(producao_tarde[1], 2):^9}|{round(producao_tarde[2], 2):^9}|{round(producao_tarde[3], 2):^9}|{round(producao_tarde[4], 2):^9}|{round(producao_tarde[5], 2):^9}|{round(total_semanal_tarde, 2):^8}|{round(media_diaria_tarde, 2):^11}|{round(proj_mensal_tarde, 2):^10}|{config.CAPACIDADE_MENSAL_PADRAO:^11}|{"":^18}|\n")
        arquivo.write(f"|         |         |         |         |         |         |         |        |           |          |           |{eficiencia_str_tarde:^18}|\n")
        arquivo.write(" ")
        arquivo.write("-"*132)
        arquivo.write(f"\n|         |         |         |         |         |         |         |        |           |          |           |{f"{round(eficiencia_noite, 2)}%":^18}|\n")
        arquivo.write(f"|  Noite  |{round(producao_noite[0], 2):^9}|{round(producao_noite[1], 2):^9}|{round(producao_noite[2], 2):^9}|{round(producao_noite[3], 2):^9}|{round(producao_noite[4], 2):^9}|{round(producao_noite[5], 2):^9}|{round(total_semanal_noite, 2):^8}|{round(media_diaria_noite, 2):^11}|{round(proj_mensal_noite, 2):^10}|{config.CAPACIDADE_MENSAL_NOITE:^11}|{"":^18}|\n")
        arquivo.write(f"|         |         |         |         |         |         |         |        |           |          |           |{eficiencia_str_noite:^18}|\n")
        arquivo.write(" ")
        arquivo.write("-"*132)
        arquivo.write(f"\n|         |         |         |         |         |         |         |        |           |          |           |{f"{round(eficiencia_total, 2)}%":^18}|\n")
        arquivo.write(f"|  Geral  |{"":^9}|{"":^9}|{"":^9}|{"":^9}|{"":^9}|{"":^9}|{round(total_semanal, 2):^8}|{round(media_diaria, 2):^11}|{round(projecao_mensal, 2):^10}|{config.CAPACIDADE_TOTAL_MENSAL:^11}|{"":^18}|\n")
        arquivo.write(f"|         |         |         |         |         |         |         |        |           |          |           |{eficiencia_str_total:^18}|\n")
        arquivo.write(" ")
        arquivo.write("-"*132)



def relatorio_operacional_json(empresa, modulo, titulo, data, horario, usuario, producao_manha, producao_tarde, producao_noite, total_semanal, projecao_mensal, eficiencia_str):

    with open("relatorio_operacional.json", "w", encoding="utf-8") as arquivo:

        arquivo.write("{\n\n")

        arquivo.write(f'"Empresa":"{empresa}",\n')
        arquivo.write(f'"Módulo":"{modulo}",\n')
        arquivo.write(f'"Título":"{titulo}",\n')
        arquivo.write(f'"Data":"{data}",\n')
        arquivo.write(f'"Horário":"{horario}",\n')
        arquivo.write(f'"Usuário":"{usuario}",\n\n')

        arquivo.write(f'"Dados":"{f"Manhã: {round(producao_manha, 2)}":^12} {f"Tarde: {round(producao_tarde, 2)}":^12} {f"Noite: {round(producao_noite, 2)}":^12}",\n\n')


        arquivo.write(f'"Resumo":"{f"Total semanal: {round(total_semanal, 2)}":^22} {f"Projeção mensal: {round(projecao_mensal, 2)}":^22}{f"Eficiência: {eficiencia_str}":^22}"\n')

        arquivo.write("\n}\n")



def relatorio_rh_json(dicionario, data, horario, usuario):

    with open("relatorio_rh.json", "w", encoding="utf-8") as arquivo:

        arquivo.write("{\n\n")

        arquivo.write(f'"Empresa":"Carangos S/A",\n')
        arquivo.write(f'"Módulo":"Rh",\n')
        arquivo.write(f'"Título":"Cadastro de funcionários",\n')
        arquivo.write(f'"Data":"{data}",\n')
        arquivo.write(f'"Horário":"{horario}",\n')
        arquivo.write(f'"Usuário":"{usuario}",')

        arquivo.write("\n\n")

        for nome in dicionario:

            arquivo.write(f'\n\n')

            arquivo.write(f'"Nome":"{nome}     Endereço: {dicionario[nome]["endereco"]}     Horas trabalhadas no mês: {dicionario[nome]["horas/mes"]}",\n')
            arquivo.write(f'"Cpf":"{dicionario[nome]["cpf"]}     Filhos: {dicionario[nome]["filhos"]}     Salário bruto: {dicionario[nome]["salario"]}",\n')
            arquivo.write(f'"Telefone":"{dicionario[nome]["telefone"]}     Cargo: {dicionario[nome]["cargo"]}     Salário líquido: {dicionario[nome]["salario_liquido"]}"\n')

        arquivo.write(f'\n')

        arquivo.write("\n}")



def caixa_10op_maior(titulo, x1, x2, x3, x4, x5,
                    x6, x7, x8, x9, x10):

    
    imprimir_lento(" " + "-"*175)
    imprimir_lento(f"|{'|':>176}")

    imprimir_lento(f"|{titulo:^175}|")

    imprimir_lento(f"|{'|':>176}")
    imprimir_lento(f"|{'-'*175}|")

    
    imprimir_lento(f"|{'|':>29}{'|':>30}{'|':>29}{'|':>29}{'|':>29}{'|':>30}")
    imprimir_lento(f"|{'|':>29}{'|':>30}{'|':>29}{'|':>29}{'|':>29}{'|':>30}")

    imprimir_lento(f"|{x1:^28}|{x2:^29}|{x3:^28}|{x4:^28}|{x5:^28}|{x6:^29}|")

    imprimir_lento(f"|{'|':>29}{'|':>30}{'|':>29}{'|':>29}{'|':>29}{'|':>30}")
    imprimir_lento(f"|{'|':>29}{'|':>30}{'|':>29}{'|':>29}{'|':>29}{'|':>30}")

    imprimir_lento(" " + "-"*175)

    
    imprimir_lento(f"|{'|':>44}{'|':>44}{'|':>44}{'|':>44}")
    imprimir_lento(f"|{'|':>44}{'|':>44}{'|':>44}{'|':>44}")

    imprimir_lento(f"|{x7:^43}|{x8:^43}|{x9:^43}|{x10:^43}|")

    imprimir_lento(f"|{'|':>44}{'|':>44}{'|':>44}{'|':>44}")
    imprimir_lento(f"|{'|':>44}{'|':>44}{'|':>44}{'|':>44}")

    imprimir_lento(" " + "-"*175)



caixa_10op_maior(
    "Menu de Gestão Financeira",
    "1- Despesas Fixas",
    "2- Custo de Insumos",
    "3- Custo Unitário Ideal",
    "4- Preço de Venda",
    "5- Custo Unitário Real",
    "6- Receita, Custos e Lucro",
    "7- Ponto de Equilíbrio",
    "8- Gerar Relatório TXT",
    "9- Gerar Relatório JSON",
    "10- Voltar"
)

