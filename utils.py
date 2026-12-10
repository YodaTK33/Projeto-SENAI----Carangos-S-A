
import time

#===============================================Funções gerais===============================================

def obter_float(mensagem):

    while True:

        try:

            a = float(input(mensagem))

        except ValueError:

            print()
            print("Digite apenas números inteiros!")
            print()


def obter_float_positivo(mensagem):

    while True:

        try:

            a = float(input(mensagem))

            if a >= 0:

                return a
            
            else:
                
                print()
                print("Digite um valor válido!")
                print()
            
        except ValueError:

            print()
            print("Digite apenas números inteiros!")
            print()


def obter_inteiro(mensagem):

    while True:

        try:

            a = int(input(mensagem))
            
        except ValueError:
            print()
            print("Digite apenas números inteiros!")
            print()


def obter_inteiro_positivo(mensagem):

    while True:

        try:

            a = int(input(mensagem))

            if a > 0:

                return a
            
            else:

                print()
                print("Digite um valor positivo!")
                print()

        except ValueError:
            print()
            print("Digite apenas números inteiros!")
            print()

def opcoes_de_escolha(mensagem, maior, menor):
    while True:
        try:

            a = int(input(mensagem))

            if a > maior:
                print()
                print("\nOpção inválida!")
                print()

            elif a < menor:
                print()
                print("\nOpção inválida!")
                print()

            else:
                return a
            
        except ValueError:
            print()
            print("\nDigite apenas números inteiros!")
            print()

def obter_sim_ou_nao(mensagem):

    while True:

        a = str(input(mensagem))

        if a in ["Não", "N", "Nã", "No", "Nao", "nao", "n", "não", "nã", "no", "na", "NAO", "NÃO", "NÃo"]:
            return False

        elif a in ["Sim", "s", "S", "Si", "Yes", "yes", "ye", "yea", "y", "y", "sim", "si", "SIM", "SiM", "sIm"]:
            return True

        else:
            print()
            print("Digite sim ou não!")
            print()

#=============================================================================================================



#===================================Funções específicas===================================

def obter_producao_manha_e_tarde(mensagem):

    import config

    while True:

        try:

            a = int(input(mensagem))

            if a > 0:

                if a <= config.CAPACIDADE_DIARIA_PADRAO:
                    return a

                else:
                    print()
                    pergunta = obter_sim_ou_nao("Produção maior que a capacidade máxima. Confirmar o valor? ")
                    print()

                    if pergunta == True:
                        return a

            else:

                print()
                print("Digite um valor positivo!")
                print()

        except ValueError:
            print()
            print("Digite apenas números inteiros!")
            print()

def obter_producao_noite(mensagem):

    import config

    while True:

        try:

            a = int(input(mensagem))

            if a > 0:

                if a <= config.CAPACIDADE_DIARIA_NOITE:
                    return a

                else:
                    print()
                    pergunta = obter_sim_ou_nao("Produção maior que a capacidade máxima. Confirmar o valor? ")
                    print()

                    if pergunta == True:
                        return a

            else:

                print()
                print("Digite um valor positivo!")
                print()

        except ValueError:
            print()
            print("Digite apenas números inteiros!")
            print()

#=========================================================================================