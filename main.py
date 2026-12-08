
import time

import interfaces

import utils


inicializar = False
def Sistema_Carangos_SA():

    if inicializar == False:
        print()
        interfaces.titulo_x100("Sistema Carangos S/A")
        print()

    interfaces.caixa_8op("Opções", "1- CRUD", "2- ", "3- ", "4- ", "5- ", "6- ", "7- ", "8- ")

    print()
    print("Digite 0 para sair")
    print()

    escolha = utils.opcoes_de_escolha("Escolha: ", 8, 0)


Sistema_Carangos_SA()   
inicializar = True