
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
        interfaces.titulo_x100("Cadastro ou login de usuário")
        print()

        usuario = utils.registro_ou_login()

        if usuario == "sair":
            break

        if usuario == "0":
            break

        data = utils.obter_data()

        horario = utils.obter_hora()

        print()
        interfaces.titulo_x100("Cadastro de funcionários")
        print()


        for i in range(5):

            nome, cpf = utils.registrar_funcionario_rh()  

            if nome.replace(" ", "") == "0":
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


            print()
            print("Digite 0 para voltar")
            print()

            telefone = utils.obter_telefone("Telefone: ")

            if telefone == "0":
                break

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

                salario = valor_hora[cargo] * (horas_trabalhadas_mes - horas_extra)

                if cargo in ["Operário", "Supervisor"]:
                    salario_extra = (valor_hora[cargo] * 1.5) * horas_extra

                else:
                    salario_extra = valor_hora[cargo] * horas_extra


            else:

                horas_extra = 0
            
                salario_extra = 0

                salario = valor_hora[cargo] * horas_trabalhadas_mes

            salario_total = salario + salario_extra


            if  salario_total <= 1500:
                porcentagem_inss = 0.075

            elif 3000 >= salario_total > 1500:
                porcentagem_inss = 0.09

            elif 4500 >= salario_total > 3000:
                porcentagem_inss = 0.12

            elif 8000 >= salario_total > 4500:
                porcentagem_inss = 0.14

            else:
                porcentagem_inss = 0.18

            if salario_total <= 2500:
                porcentagem_irrf = 0

            elif 3500 >= salario_total > 2500:
                porcentagem_irrf = 0.075

            elif 4500 >= salario_total > 3500:
                porcentagem_irrf = 0.15

            elif 5500 >= salario_total > 4500:
                porcentagem_irrf = 0.225

            else:
                porcentagem_irrf = 0.275

            irrf_filho_mensal = 190
            
            imposto_por_filho = irrf_filho_mensal * filhos

            desconto_inss = salario_total * porcentagem_inss

            desconto_irrf = salario_total * porcentagem_irrf

            salario_liquido = salario_total - desconto_irrf - desconto_inss - imposto_por_filho


            funcionarios[nome] = {

                "cpf":cpf,
                "endereco":endereco,
                "DDD":ddd,
                "telefone":telefone,
                "filhos":filhos,
                "cargo":cargo,
                "horas/mes":horas_trabalhadas_mes,
                "horas_extra":horas_extra,
                "salario":round(salario_total, 2),
                "porcentagem_inss":f"{porcentagem_inss*100}",
                "porcentagem_irrf":f"{porcentagem_irrf*100}",
                "desconto_inss":f"{round(desconto_inss, 2)}",
                "desconto_irrf":f"{round(desconto_irrf, 2)}",
                "irrf_filhos":f"{round(imposto_por_filho, 2)}",
                "salario_liquido":f"{round(salario_liquido, 2)}"

            }

        utils.registrar_relatorio_rh_json()

        #Limpar funcionarios_temporarios para uma futura execução
        with open("funcionarios_temporarios.txt", "w", encoding="utf-8") as arquivo:
            pass
        
        interfaces.relatorio_rh("relatorio_rh.txt", funcionarios, data, horario, usuario)

        interfaces.relatorio_rh_json(funcionarios, data, horario, usuario)

        break



    



