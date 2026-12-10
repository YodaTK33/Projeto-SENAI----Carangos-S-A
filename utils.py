
import time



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

                break
            
            else:
                
                print()
                print("Digite um valor válido!")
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