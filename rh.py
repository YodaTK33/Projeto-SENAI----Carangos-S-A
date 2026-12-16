
import interfaces

import time

import utils

import config

import json

funcionarios = {}

def rh():

    while True:

        while True:
            print()
            interfaces.titulo_x100("RH")
            print()

            print()
            print("Digite 0 para voltar")
            print()

            a = input("Pressione qualquer tecla para continuar\n\n")
            break

        if a.replace(" ", "") == "0":
            break

        print()
        interfaces.titulo_x100("Cadastro de funcionários")
        print()


        for i in range(5):

            print()
            print("Digite 0 para voltar")
            print()

            nome = utils.obter_nome("Nome: ")
            if nome.replace(" ", "") == "0":
                break

            print()

            while True:

                cpf = utils.obter_cpf("Cpf: ")

                if len(funcionarios) == 0:
                    break

                valido = True

                for i in funcionarios:

                    if cpf == funcionarios[i]["cpf"]:

                        valido = False

                if valido == False:

                    while True:
                        print()
                        print("Cpf já registrado!")
                        print()
                        input("Pressione qualquer tecla para continuar")
                        break
                if valido == True:
                    break


            print()
            print("Digite 0 para voltar")
            print()

            endereco = utils.obter_endereco("Endereço: ")
            if endereco.replace(" ", "") == "0":
                break

            print()

            ddd = utils.obter_DDD("DDD: ")

            print()

            telefone = utils.obter_telefone("Telefone: ")

            print()

            filhos = utils.obter_inteiro_positivo_ou_zero("Filhos: ")

            print()

            interfaces.caixa_4op("Cargos", "1- Operário", "2- Supervisor", "3- Gerente", "4- Diretor")

            print()
            print("Operário e Supervisor: acréscimo de 50% nas horas extras")
            print()
            print("Digite 0 para voltar")
            print()

            cargo = utils.opcoes_de_escolha("Cargo: ",4, 0)
            if cargo == 0:
                break

            match cargo:
                case 1:
                    cargo = "Operário"

                case 2:
                    cargo = "Supervisor"

                case 3:
                    cargo = "Gerente"

                case 4:
                    cargo = "Diretor"

            valor_hora = {

                "Operário":20,
                "Supervisor":45,
                "Gerente":70,
                "Diretor":100
            }

            print()

            horas_trabalhadas_mes = utils.obter_horas_trabalhadas("Horas trabalhadas: ")

            print()

            if horas_trabalhadas_mes > 160:
                horas_extra = horas_trabalhadas_mes - 160

            salario_extra = (valor_hora[cargo] * 1.5) * horas_extra

            salario = valor_hora[cargo] * horas_trabalhadas_mes

            salario_total = salario + salario_extra

            if  salario <= 1500:
                porcentagem_inss = 0.075

            elif 3000 <= salario > 1500:
                porcentagem_inss = 0.09

            elif 4500 <= salario > 3000:
                porcentagem_inss = 0.12

            elif 8000 <= salario > 4500:
                porcentagem_inss = 0.14

            else:
                porcentagem_inss = 18

            if salario <= 2500:
                porcentagem_irrf = 0

            elif 3500 <= salario > 2500:
                porcentagem_irrf = 0.075

            elif 4500 <= porcentagem_irrf > 3500:
                porcentagem_irrf = 0.15

            elif 5500 <= porcentagem_irrf > 4500:
                porcentagem_irrf = 0.225

            else:
                porcentagem_irrf = 0.275

            desconto_inss = salario * porcentagem_inss

            desconto_irrf = salario * porcentagem_irrf

            salario_liquido = salario_total - desconto_irrf - desconto_inss

            irrf_filho_mensal = 190

            imposto_por_filho = irrf_filho_mensal = filhos

            funcionarios[nome] = {

                "cpf":cpf,
                "endereco":endereco,
                "DDD":ddd,
                "telefone":telefone,
                "filhos":filhos,
                "cargo":cargo,
                "horas/mes":horas_trabalhadas_mes,
                "horas_extra":horas_extra,
                "salario":salario,
                "porcentagem_inss":f"{porcentagem_inss*100}",
                "porcentagem_irrf":f"{porcentagem_irrf*100}",
                "desconto_inss":f"{round(desconto_inss, 2)}",
                "desconto_irrf":f"{round(desconto_irrf, 2)}",
                "irrf_filhos":f"{round(imposto_por_filho, 2)}",
                "salario_liquido":f"{round(salario_liquido, 2)}"

            }

        interfaces.relatorio_rh("relatorio_rh.txt", funcionarios)
        break



    



