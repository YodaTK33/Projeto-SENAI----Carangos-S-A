
import time

#===============================================Funções gerais===============================================

def obter_float(mensagem):

    while True:

        try:

            a = float(input(mensagem))
            return a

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
            return a
            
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


def obter_inteiro_positivo_ou_zero(mensagem):

    while True:

        try:

            a = int(input(mensagem))

            if a >= 0:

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


def obter_nome(mensagem):

    while True:

        a = str(input(mensagem))

        if a.isalpha():
            return a

        else:
            print()
            print("Digite um nome válido!")
            print()

def obter_cpf(mensagem):

    while True:

        cpf = str(input(mensagem))

        if len(cpf.replace(".", "").replace("-", "")) == 11:

            cpf = cpf.replace(".", "").replace("-", "")

            cpf = f"{cpf[0:3]}.{cpf[3:6]}.{cpf[6:9]}-{cpf[9:11]}"

            return cpf

        elif len(cpf.replace(".", "").replace("-", "")) < 11:

            print()
            print("Cpf inválido! Muito pequeno.")
            print()

        elif len(cpf.replace(".", "").replace("-", "")) > 11:

            print()
            print("Cpf inválido! Muito longo.")
            print()

        elif cpf.isalpha():

            print()
            print("Cpf inválido!")
            print()


def obter_endereco(mensagem):

    while True:

        a = str(input(mensagem))

        if 4 <=  len(a) <= 24:
            return a

        if len(list(a)) > 24:
            print()
            print("Nome de endereço muito longo!")
            print()


        
        else:
            print()
            print("Digite um endereço válido!")
            print()

def obter_DDD(mensagem):

    while True:

        a = int(input(mensagem))

        if len(str(a)) == 2:
            return a

        elif len(str(a)) > 2:
            print()
            print("DDD muito grande!")
            print()
        else:
            print()
            print("DDD muito curto!")
            print()


def obter_telefone(mensagem):

    while True:

        try:
            a = int(input(mensagem))

            if len(str(a)) == 9:
                return a

            elif len(str(a)) > 9:

                print()
                print("Telefone muito longo!")
                print()

            elif len(str(a)) < 9:
                print()
                print("Telefone muito curto!")
                print()

        except ValueError:

            print()
            print("Digite apenas número inteiros!")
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


def obter_horas_trabalhadas(mensagem):

    while True:

        print("Max: 300")
        a = int(input(mensagem))

        if 300 <= a >= 0:
            return a

        else:
            print()
            print("Digite um valor válido!")
            print()


def eficiencia_string(eficiencia):

    if eficiencia >= 160:
        eficiencia = "Acima da meta"
        return eficiencia

    if 160 > eficiencia >= 95:
        eficiencia = "Excelente"
        return eficiencia

    if 95 > eficiencia >= 85:
        eficiencia = "Adequada"
        return eficiencia

    else:
        eficiencia = "Abaixo da meta"
        return eficiencia
#=========================================================================================

