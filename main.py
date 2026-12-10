
import time

import interfaces

import utils

import operacional

import rh

import financeiro

inicializar = False
def Sistema_Carangos_SA():

    while True:

        if inicializar == False:
            print()
            interfaces.titulo_x100("Sistema Carangos S/A")
            print()

        interfaces.caixa_4op("Opções", "1- CRUD", "2- ", "3- ", "4- ", "5- ", "6- ", "7- ", "8- ")

        print()
        print("Digite 0 para sair")
        print()

        escolha = utils.opcoes_de_escolha("Escolha: ", 4, 0)

        match escolha:

            case 1:
                operacional.operacional()

            case 2:
                pass

            case 3:
                pass

            case 4:
                rh.rh()

            case 0:
                break

Sistema_Carangos_SA()   
inicializar = True


