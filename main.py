
import time

import interfaces

import utils

import operacional

import rh

import financeiro

from estoque import cadastrar_estoque


inicializar = False

def Sistema_Carangos_SA():

    while True:

        if inicializar == False:
            print()
            interfaces.titulo_x100("Sistema Carangos S/A")
            print()

        interfaces.caixa_4op("Opções", "1- Operacional", "2- Estoque", "3- Financeiro", "4- Recursos Humanos")

        print()
        print("Digite 0 para sair")
        print()

        escolha = utils.opcoes_de_escolha("Escolha: ", 4, 0)
        print()

        match escolha:

            case 1:
                operacional.operacional()

            case 2:
                cadastrar_estoque()

            case 3:
                financeiro.financeiro()

            case 4:
                rh.rh()

            case 0:
                break

Sistema_Carangos_SA()   
inicializar = True


