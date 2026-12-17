import titulo
import time
from rich.console import Console

import os

console = Console()




#Obter um inteiro
def obterint(x):
    while True:

        #try tenta executar um código, mas requer um except Value error para funcionar
        try:

            #Return encerra a repetição While True e retorna um valor
            return int(input(x))

        #Exceto Valor erro. Ele impede o código de quebrar se der erro, ou algo assim
        #   eu sei que funciona.
        except ValueError:
            print("\nDigite apenas números inteiros!")


def obterint_colorido(x, cor):
    while True:

        #try tenta executar um código, mas requer um except Value error para funcionar
        try:

            #Return encerra a repetição While True e retorna um valor
            return int(console.input(f"[{cor}]{x}[/{cor}]"))

        #Exceto Valor erro. Ele impede o código de quebrar se der erro, ou algo assim
        #   eu sei que funciona.
        except ValueError:
            console.print(f"\n[{cor}]Digite apenas números inteiros![/{cor}]")


def obterint_positivo(x):
    while True:
        try:
        
            #Return encerra a repetição While True e retorna um valor
            a= int(input(x))
            
            if a > 0:
                return a
            else:
                obterint_positivo(x)
        
            #Exceto Valor erro. Ele impede o código de quebrar se der erro, ou algo assim
            #   eu sei que funciona.
        except ValueError:
            print("\nDigite apenas números inteiros!")


def obterint_positivo_colorido(x, cor):
    while True:
        try:
        
            #Return encerra a repetição While True e retorna um valor
            a= int(console.input(f"[{cor}]{x}[/{cor}]"))

            if a > 0:
                return a
            
            else:
                console.print(f"\n[{cor}]Digite um número positivo![/{cor}]\n")
                return obterint_positivo_colorido(x, cor)
        
            #Exceto Valor erro. Ele impede o código de quebrar se der erro, ou algo assim
            #   eu sei que funciona.
        except ValueError:
            console.print(f"\n[{cor}]Digite apenas números inteiros![/{cor}]\n")


def obterint_positivo_com0_colorido(x, cor):
    while True:
        try:
        
            #Return encerra a repetição While True e retorna um valor
            a= int(console.input(f"[{cor}]{x}[/{cor}]"))

            if a >= 0:
                return a
            
            else:
                console.print(f"\n[{cor}]Digite um número positivo![/{cor}]\n")
                return obterint_positivo_colorido(x, cor)
        
            #Exceto Valor erro. Ele impede o código de quebrar se der erro, ou algo assim
            #   eu sei que funciona.
        except ValueError:
            console.print(f"\n[{cor}]Digite apenas números inteiros![/{cor}]\n")


#Nem me pergunte, foi um teste que funcionou em algum momento específico. 
#   Mas é útil
def limite_num_textos(mensagem, maior, menor):
    while True:
        try:
            a = int(input(mensagem))
            if a > maior:
                print("\nOpção inválida!")
            elif a < menor:
                print("\nOpção inválida!")
            else:
                return a
        except ValueError:
            print("\nDigite apenas números inteiros!")


def obter_senha(mensagem, maiordigitos, menordigitos):
    while True:
        try:
            a = int(input(mensagem))
            if len(str(a)) > maiordigitos:
                print("Digite uma senha de 4 digitos!")
            elif a < menordigitos:
                print("Digite uma senha de 4 digitos")
            else:
                return a
        except ValueError:
            print("\nDigite apenas números inteiros!")

        
#Obter float. Mesmo conceito
def obterfloat(x):
    while True:
        try:
            return float(input(x))
        except ValueError:
            print("\nDigite apenas números!")

def obterstr(x):
    while True:
        a = input(x)
        if a.isalpha():
            return a
        else:
            print("\nDigite um nome válido!\n")

def obterstr_colorido(x, cor):
    while True:
        a = console.input(f"[{cor}]{x}[/{cor}]")
        if a.strip() and a.replace(" ", "").isalpha():
            return a.strip()
        else:
            console.print(f"\n[bold red]Digite um nome válido![/bold red]\n")


def obter_s_n(x):  
    while True:
        a = input(x)
        if a == "s":
            return True
        elif a == "n":
            return False
        else:
            print("\nDigite s ou n!")
        
def obtergmail(x):
    while True:
        a = input(x)
        if len(a) < 12:
            print("\nDigite um gmail válido!")
        elif len(a) > 40:
            print("\nGmail inválido! Muito longo.")
        elif not a.endswith("@gmail.com"):
            print("\nDigite um gmail válido!")
        else: 
            return a

def obterfloatcolorido(mensagem, cor):
    while True:
        try:
            return float(console.input(f"[{cor}]{mensagem}[/{cor}]"))
        except ValueError:
            console.print("\n[bold red]Digite apenas números![/bold red]")



def obterfloatpositivo(x):
    while True:
        try:
            a = float(input(x))
            if a > 0:
                return a
            else:
                print("Digite um número positivo!")
        except ValueError:
            print("\nDigite apenas números!")


#"Finalizando encaminhamento!", "Encerrando..."
def continuar_programa(x):
    while True:
        continuar = console.input("\n[italic green1]Recomeçar? (s/n): [/italic green1]")
        print()
        if continuar == "s":
            #Esse é um teste CONDICIONAL!!!!!!!!
            return True
        elif continuar == "n":
            titulo.t60xx6_1_colorido(x, "bold yellow", "green")
            break
        else:
            
            print("-"*40)
            print("\nDigite sim ou não!\n")
            print("-"*40)
            print()
    print()

#"Programa encerrado. Pode fechar se quiser!"
#Acima um exemplo de frase para usar nessa função


#Abaixo, uma função desatualizada. Mais em baixo fiz uma versão colorida e otimizada dela.
def encerrar_programa(x):
    b = 0
    titulo.t60xx6_1(x)
    while True:
        a = input("\nAperte ENTER para fechar\n")
        if a == "":
            #Esse é um teste final!!!!!
            break
        else:
            pass
    for i in range(0,12490000,1):
        a = [1, 2500000, 5000000, 7500000, 9990000, 12490000]
        if i in a:
            b +=1
            print(f"Encerrando em {b}...")



# Ignore, isso eu vi na internet e quis copiar. Ele organiza uma lista de números
#       do menor para o maior tente chamar essa
#         função assim: organizar_numeros(7,10,2,3,1,4,5,6,15,12000,13,12)
#
#           Veja ele organizar esses números e reportar uma lista limpa e clara. Além disso, ele
#               printa cada movimento de números que faz.

def organizar_numeros(listanum):
    v = [listanum]
    for i in range(len(v) - 1):
        m = i
        for j in range(i + 1, len(v)):
            if v[j] < v[m]:
                m = j
        print(v)
        v[i], v[m] = v[m], v[i]
        time.sleep(1)
    print(v)

    #Abaixo, um exemplo do código que vi na internet.

    # v = [5, 2, 7, 1, 8, 3, 6, 4, 10, 13, 9, 12, 11]
    # for i in range(len(v) - 1):
    #     m = i
    #     for j in range(i + 1, len(v)):
    #         if v[j] < v[m]:
    #             m = j
    #     print(v)
    #     v[i], v[m] = v[m], v[i]
    #     time.sleep(1)
    # print(v)












def continuar_programa_colorido(t1, t2, cor1, cor2, cor_borda, cor_prints ):
    while True:
        continuar = console.input(f"\n[{cor_prints}]Continuar? (s/n):[/{cor_prints}] ")
        print()
        if continuar == "s":
            #Esse é um teste CONDICIONAL!!!!!!!!
            return True
        elif continuar == "n":
            titulo.t60xx6_2_colorido(t1, t2, cor1, cor2, cor_borda)
            break
        else:
            
            print("-"*40)
            console.print(f"\n[{cor_prints}]Digite sim ou não![/{cor_prints}]\n")
            print("-"*40)
            print()
    print()





def encerrar_programa_colorido(t1, cortitulo, cor_borda, cor_prints):
    b = 0
    titulo.t60xx6_1_colorido(t1, cortitulo, cor_borda)
    while True:
        console.print("[green]voltar[/green]")

        console.print("")
        a = console.input(f"\n[{cor_prints}]Aperte ENTER para fechar[/{cor_prints}]\n")
        if a == "":
            #Esse é um teste final!!!!!
            break
        elif a == "voltar":
            return True
        else:
            pass

    #essa porra faz a contagem final. Eu vi que o pc demorava para contar de 1 até algum número alto.
    #       Então resolvi usar essa demora como parâmetro para medir o tempo. Depois eu descobri
    #           o import time. Muito mais fácil de usar
    for i in range(0,12490000,1):
        a = [1, 2500000, 5000000, 7500000, 9990000, 12490000]
        if i in a:
            b +=1
            console.print(f"[{cor_prints}]Encerrando em {b}...[/{cor_prints}]")    
    return False






def esperar(x):
    time.sleep(x)






def obterfloatpositivo_colorido(mensagem, cor):
    while True:
        try:
            a = float(console.input(f"[{cor}]{mensagem}[/{cor}]"))
            if a > 0:
                return a
            else:
                console.print("\n[bold red]Digite um número positivo![/bold red]")
        except ValueError:
            console.print("\n[bold red]Digite apenas números![/bold red]")




def obterfloatpositivo_com0_colorido(x, cor):
    while True:
        try:
            a = float(console.input(f"[{cor}]{x}[/{cor}]"))
            if a >= 0:
                return a
            else:
                console.print("\n[bold red]Digite um número positivo![/bold red]")
        except ValueError:
            console.print("\n[bold red]Digite apenas números![/bold red]")


def onibus_andando():

    while True:
        titulo.pixel_art_onibus_print("Nome")
        time.sleep(0.2)
        print("\033[H\033[J", end="")
        titulo.pixel_art_onibus_andando1_print("Nome")
        time.sleep(0.2)
        print("\033[H\033[J", end="")
        titulo.pixel_art_onibus_andando2_print("Nome")
        time.sleep(0.2)
        print("\033[H\033[J", end="")

    #print("\x1b[H\x1b[J", end="")

    #\033[0J	Apaga do cursor até o final da tela.

    #\033[1J	Apaga do início da tela até o cursor.

    #\033[2J	Apaga toda a tela.

    #\033[3J	Apaga o conteúdo do buffer de rolagem em terminais que oferecem esse suporte.

    #\033[A	Move o cursor uma linha para cima.

    #\033[B	Move o cursor uma linha para baixo.

    #\033[C	Move o cursor uma coluna para a direita.

    #\033[D	Move o cursor uma coluna para a esquerda.

    #\033[K	Apaga do cursor até o final da linha.

    #\033[1K	Apaga do início da linha até o cursor.

    #\033[2K	Apaga a linha inteira.

    #print("\033[31mTexto vermelho")

    #print("\033[32mTexto verde")

    #print("\033[33mTexto amarelo")

    #print("\033[34mTexto azul")

    #print("\033[1;31mTexto vermelho em negrito\033[0m")

    # Código	Cor
    #
    # 30	    Preto
    # 31	    Vermelho
    # 32	    Verde
    # 33	    Amarelo
    # 34	    Azul
    # 35	    Magenta
    # 36	    Ciano
    # 37	    Branco


def obter_sim_ou_nao(mensagem):
    while True:

        a = str(input(mensagem))

        if a in ["Não", "N", "Nã", "No", "Nao", "nao", "n", "não", "nã", "no", "na", "NAO", "NÃO", "NÃo"]:
            return 0

        elif a in ["Sim", "s", "S", "Si", "Yes", "yes", "ye", "yea", "y", "y", "sim", "si", "SIM", "SiM", "sIm"]:
            return 1

        else:
            print()
            print("Digite sim ou não!")
            print()

