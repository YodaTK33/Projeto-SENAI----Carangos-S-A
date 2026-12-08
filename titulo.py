import time
from rich.console import Console
from rich.text import Text
from rich.markup import escape


#Tem que executar esse comando no terminal para que os imports como rich.console e rich.text funcionem

#python -m pip install rich

#depois espera um pouquinho e tenta fechar e abrir o vs code que o código roda tranquilo.

console = Console()

#animação do texto, para que seja imprimido lentamente.
def imprimir_lento(texto, velocidade=0.001):
    for i in texto:
        print(i, end="", flush=True)
        time.sleep(velocidade)
    print()





#Mais e mais testes para entender como personalizar a inferface
#   agora com cores!!!
def imprimir_lento_cor(texto, velocidade=0.001, cor="green"):
    for i in texto:

        # escape 
        console.print(escape(i),style=cor, end="")
        time.sleep(velocidade)
    print()


#Alguma tentativa perdida.
def imprimir_colorido(texto, cor="green"):
    for i in texto:
        console.print



# 
def imprimir_lento_cor2(texto, velocidade=0.001, cor="green"):
    for i in texto:
        caractere_colorido = Text(i, style=cor)
        console.print(caractere_colorido, end="")
        time.sleep(velocidade)
    print()
    


#Teste↓↓↓↓
def imprimir_lento2(texto1, texto2, velocidade=0.001):
    for i in texto1:
        print(i, end="", flush=True)
        time.sleep(velocidade)
    for i in texto2:
        print (i, end="", flush=True)
        time.sleep(velocidade)
    print()


def print_colorido(texto, cor):
    console.print(f"[{cor}]{texto}[/{cor}]")


def t60x3_1(titulo):
    
    imprimir_lento(" "+"-"*60)
    imprimir_lento(f"|{"|":>61}")
    imprimir_lento(f"|{titulo:^60}{"|":>}")
    imprimir_lento(f"|{"|":>61}")
    imprimir_lento(" "+"-"*60)
    print()



# ------------------------------------------------------------
#|                                                            |
#|                           titulo                           |
#|                                                            |
# ------------------------------------------------------------

def t80x3_1(titulo):
    
    imprimir_lento(" "+"-"*80)
    imprimir_lento(f"|{"|":>81}")
    imprimir_lento(f"|{titulo:^80}{"|":>}")
    imprimir_lento(f"|{"|":>81}")
    imprimir_lento(" "+"-"*80)
    print()

# --------------------------------------------------------------------------------
#|                                                                                |
#|                                     titulo                                     |
#|                                                                                |
# --------------------------------------------------------------------------------

def titulo_decorado_x100(titulo):
    
    imprimir_lento(" "+"-"*100)

    imprimir_lento(fr"|\{"/":>99}{"|":>}")

    imprimir_lento(fr"| \{"_"*96:^96}{"/":>}{"|":>2}")

    imprimir_lento(f"|{"-"*96:>98}{"|":>3}")

    imprimir_lento(f"|{"/":>2}{"\\":>97}{"|":>2}")

    imprimir_lento(f"|{"<":>1}{titulo:^98}{">":>}{"|":>}")

    imprimir_lento(f"|{"\\":>2}{"/":>97}{"|":>2}")

    imprimir_lento(f"|{"-"*96:>98}{"|":>3}")

    imprimir_lento(fr"| /{"\u203e"*96:^96}{"\\":>}{"|":>2}")

    imprimir_lento(f"|/{"\\":>99}{"|":>}")
    
    imprimir_lento(" "+"-"*100)
    print()



def t60xx6_1(titulo):
    
    imprimir_lento(" "+"-"*60)

    imprimir_lento(fr"|\{"/":>59}{"|":>}")

    imprimir_lento(fr"| \{"_"*56:^56}{"/":>}{"|":>2}")

    imprimir_lento(f"|{"-"*56:>58}{"|":>3}")

    imprimir_lento(f"|{"/":>2}{"\\":>57}{"|":>2}")

    imprimir_lento(f"|{"<":>1}{titulo:^58}{">":>}{"|":>}")

    imprimir_lento(f"|{"\\":>2}{"/":>57}{"|":>2}")

    imprimir_lento(f"|{"-"*56:>58}{"|":>3}")

    imprimir_lento(fr"| /{"\u203e"*56:^56}{"\\":>}{"|":>2}")

    imprimir_lento(f"|/{"\\":>59}{"|":>}")
    imprimir_lento(" "+"-"*60)
    print()

# ------------------------------------------------------------
#|\                                                          /|
#| \________________________________________________________/ |
#|  --------------------------------------------------------  |
#| /                                                        \ |
#|<                          titulo                          >|
#| \                                                        / |
#|  --------------------------------------------------------  |
#| /‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾\ |
#|/                                                          \|
# ------------------------------------------------------------

def box60x_2(x, y, n1, n2):
    
    imprimir_lento(" "+"-"*62)
    imprimir_lento(f"|{"|":>31}{"|":>32}")
    imprimir_lento(f"|{x:^30}{"|":>}{y:^30}{"|":>2}")
    imprimir_lento(f"|{n1:^30}{"|":>}{n2:^30}{"|":>2}")
    imprimir_lento(f"|{"|":>31}{"|":>32}")
    imprimir_lento(" "+"-"*62)
    print()

# --------------------------------------------------------------
#|                              |                               |
#|              x               |              y                |
#|              n1              |              n2               |
#|                              |                               |
# --------------------------------------------------------------

def box60x5_1(x, y):
    
    imprimir_lento(" "+"-"*61)
    imprimir_lento(f"|{"|":>31}{"|":>32}")
    imprimir_lento(f"|{"|":>31}{"|":>32}")
    imprimir_lento(f"|{x:^30}{"|":>}{y:^30}{"|":>2}")
    imprimir_lento(f"|{"|":>31}{"|":>32}")
    imprimir_lento(f"|{"|":>31}{"|":>32}")
    imprimir_lento(" "+"-"*61)
    print()

#     -------------------------------------------------------------
#    |                              |                               |
#    |                              |                               |
#    |              x               |              y                |
#    |                              |                               |
#    |                              |                               |
#     -------------------------------------------------------------

def box80x4_3(x, y, z, n1, n2, n3):
    
    imprimir_lento(" "+"-"*81)
    imprimir_lento(f"|{"|":>27}{"|":>26}{"|":>29}")
    imprimir_lento(f"| {x:^25}|{y:^25}|{z:^25}{"|":>4}")
    imprimir_lento(f"| {n1:^25}|{n2:^25}|{n3:^25}{"|":>4}")
    imprimir_lento(f"|{"|":>27}{"|":>26}{"|":>29}")
    imprimir_lento(" "+"-"*81)
    print()

#    ---------------------------------------------------------------------------------
#   |                          |                         |                            |
#   |             x            |            y            |            z               |
#   |            n1            |           n2            |           n3               |
#   |                          |                         |                            |
#    ---------------------------------------------------------------------------------


def cardapio1(produto1,preco1,produto2,preco2):
    imprimir_lento(" "+"-"*101)
    imprimir_lento(f"| {"|":>49}{"|":>52}")
    imprimir_lento(f"| {"|":>49}{"|":>52}")
    imprimir_lento(f"| {produto1:^48}{"|":>}{produto2:^51}{"|":>}")
    imprimir_lento(f"| {preco1:^48}{"|":>}{preco2:^51}{"|":>}")
    imprimir_lento(f"| {"|":>49}{"|":>52}")
    imprimir_lento(f"| {"Serviços:":^48}{"|":>}{"Serviços:":^51}{"|":>}")
    imprimir_lento(f"| {"|":>49}{"|":>52}")
    imprimir_lento(f"| {"Café da manhã":^48}{"|":>}{"Café, Almoço, Jantar e Translado":^51}{"|":>}")
    imprimir_lento(f"| {"|":>49}{"|":>52}")
    imprimir_lento(f"| {"|":>49}{"|":>52}")
    imprimir_lento(" "+"-"*101)
    
# cardapio1("Executivo", "R$: 100,00", "Deluxe", "R$: 120,00")


def box100x4_3(x, y, z, n1, n2, n3):
    
    imprimir_lento(" "+"-"*101)
    imprimir_lento(f"| {"|":>33}{"|":>35}{"|":>33}")
    imprimir_lento(f"| {x:^32}{"|":>1}{y:^34}{"|":^}{z:^32}{"|":<}")
    imprimir_lento(f"| {n1:^32}{"|":>1}{n2:^34}{"|":^}{n3:^32}{"|":<}")
    imprimir_lento(f"| {"|":>33}{"|":>35}{"|":>33}")
    imprimir_lento(" "+"-"*101)
    print()

# box100x4_3("Pepsi", "Coca", "Água", "R$:5,00", "R$:6,00", "R$:4,00")

# -----------------------------------------------------------------------------------------------------
#|                                 |                                  |                                |
#|                x                |                y                 |               z                |
#|                n1               |                n2                |               n3               |
#|                                 |                                  |                                |
# -----------------------------------------------------------------------------------------------------

def box100x4_4(x, y, z, d, n1, n2, n3, n4):
    
    imprimir_lento(" "+"-"*100)                                                                               
    imprimir_lento(f"|{"|":>25}{"|":>25}{"|":>25}{"|":>26}")
    imprimir_lento(f"|{x:^24}{"|"}{y:^24}{"|"}{z:^24}{"|"}{d:^25}{"|":>1}")
    imprimir_lento(f"|{n1:^24}{"|"}{n2:^24}{"|"}{n3:^24}{"|"}{n4:^25}{"|":>1}")
    imprimir_lento(f"|{"|":>25}{"|":>25}{"|":>25}{"|":>26}")
    imprimir_lento(" "+"-"*100)
    print()

# ----------------------------------------------------------------------------------------------------
#|                        |                        |                        |                         |
#|           x            |           y            |           z            |            d            |
#|           n1           |           n2           |           n3           |           n4            |
#|                        |                        |                        |                         |
# ----------------------------------------------------------------------------------------------------
def t60xx6_2(t1,t2):

    
    imprimir_lento(" "+"-"*60)
    imprimir_lento(fr"|\{"/":>59}{"|":>}")

    imprimir_lento(fr"| \{"_"*56:^56}{"/":>}{"|":>2}")

    imprimir_lento(f"|{"-"*56:>58}{"|":>3}")

    imprimir_lento(f"|{"/":>2}{"|":>28}{"\\":>29}{"|":>2}")

    imprimir_lento(f"|{"<":<}{t1:^28}{"|":<}{t2:^28}{">":>2}{"|":>1}")

    imprimir_lento(f"|{"\\":>2}{"|":>28}{"/":>29}{"|":>2}")

    imprimir_lento(f"|{"-"*56:>58}{"|":>3}")

    imprimir_lento(f"| /{"\u203e"*56:^56}{"\\":>}{"|":>2}")

    imprimir_lento(f"|/{"\\":>59}{"|":>}")
    imprimir_lento(" "+"-"*60)
    print()

# ------------------------------------------------------------
#|\                                                          /|
#| \________________________________________________________/ |
#|  --------------------------------------------------------  |
#| /                           |                            \ |
#|<             t1             |             t2              >|
#| \                           |                            / |
#|  --------------------------------------------------------  |
#| /‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾\ |
#|/                                                          \|
# ------------------------------------------------------------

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
    print()
    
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

titulo_decorado_x100("Ola")

def titulo2_decorado_x100(titulo1, titulo2):
    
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
    print()
    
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



def titulo_3opcoes(titulo, x1, x2, x3):
    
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
    print()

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




def titulo_2opcoes(titulo, x1, x2):
    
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
    print()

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


def titulo_4opcoes(titulo, x1, x2, x3, x4):
    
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
    print()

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


def titulo_4opcoes_120(titulo, x1, x2, x3, x4):
    
    imprimir_lento(" "+"-"*124)
    imprimir_lento(f"|{"|":>125}")
    imprimir_lento(f"|{titulo:^124}{"|":>}")
    imprimir_lento(f"|{"|":>125}")
    imprimir_lento(f"|{"-"*124}{"|":>}")
    imprimir_lento(f"|{"|":>31}{"|":>31}{"|":>31}{"|":>32}")
    imprimir_lento(f"|{"|":>31}{"|":>31}{"|":>31}{"|":>32}")
    imprimir_lento(f"|{x1:^30}{"|"}{x2:^30}{"|"}{x3:^30}{"|"}{x4:^30}{"|":>2}")
    imprimir_lento(f"|{"|":>31}{"|":>31}{"|":>31}{"|":>32}")
    imprimir_lento(f"|{"|":>31}{"|":>31}{"|":>31}{"|":>32}")
    imprimir_lento(" "+"-"*124)
    print()


#  ----------------------------------------------------------------------------------------------------------------------------
# |                                                                                                                            |
# |                                                           titulo                                                           |
# |                                                                                                                            |
# |----------------------------------------------------------------------------------------------------------------------------|
# |                              |                              |                              |                               |
# |                              |                              |                              |                               |
# |              x1              |              x2              |              x3              |              x4               |
# |                              |                              |                              |                               |
# |                              |                              |                              |                               |
#  ----------------------------------------------------------------------------------------------------------------------------


def titulo_5opcoes(titulo, x1, x2, x3, x4, x5):
    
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
    print()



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

def caixa_de_escolhas_6opcoes_semcor(titulo, x1, x2, x3, x4, x5, x6):
    
    imprimir_lento(" "+"-"*125)
    imprimir_lento(f"|{"|":>126}")

    console.print(f"|{titulo:^125}{"|":>}")

    imprimir_lento(f"|{"|":>126}")
    imprimir_lento(f"|{"-"*125}{"|":>}")
    imprimir_lento(f"|{"|":>21}{"|":>21}{"|":>21}{"|":>21}{"|":>21}{"|":>21}")
    imprimir_lento(f"|{"|":>21}{"|":>21}{"|":>21}{"|":>21}{"|":>21}{"|":>21}")

    console.print(f"|{x1:^20}{"|"}{x2:^20}{"|"}{x3:^20}{"|"}{x4:^20}{"|"}{x5:^20}{"|"}{x6:^20}{"|":>}")

    imprimir_lento(f"|{"|":>21}{"|":>21}{"|":>21}{"|":>21}{"|":>21}{"|":>21}")
    imprimir_lento(f"|{"|":>21}{"|":>21}{"|":>21}{"|":>21}{"|":>21}{"|":>21}")
    imprimir_lento(" "+"-"*125)
    print()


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





def titulo_3opcoes_maior(titulo, x1, x2, x3):
    
    imprimir_lento(" "+"-"*122)
    imprimir_lento(f"|{"|":>123}")
    imprimir_lento(f"|{titulo:^122}{"|":>}")
    imprimir_lento(f"|{"|":>123}")
    imprimir_lento(f"|{"-"*122}{"|":>}")
    imprimir_lento(f"|{"|":>41}{"|":>41}{"|":>41}")
    imprimir_lento(f"|{"|":>41}{"|":>41}{"|":>41}")
    imprimir_lento(f"|{x1:^40}{"|"}{x2:^40}{"|"}{x3:^40}{"|":>}")
    imprimir_lento(f"|{"|":>41}{"|":>41}{"|":>41}")
    imprimir_lento(f"|{"|":>41}{"|":>41}{"|":>41}")
    imprimir_lento(" "+"-"*122)
    print()

# --------------------------------------------------------------------------------------------------------------------------
#|                                                                                                                          |
#|                                                          titulo                                                          |
#|                                                                                                                          |
#|--------------------------------------------------------------------------------------------------------------------------|
#|                                        |                                        |                                        |
#|                                        |                                        |                                        |
#|                   x1                   |                   x2                   |                   x3                   |
#|                                        |                                        |                                        |
#|                                        |                                        |                                        |
# -------------------------------------------------------------------------------------------------------------------------- 



def titulo_bonito(titulo):
    imprimir_lento(" " + "-"*81)
    imprimir_lento(fr"|\{"/":>80}{"|":>}")
    imprimir_lento(fr"| \{"_"*77}/{"|":>2}")
    imprimir_lento(f"|{"-"*77:>79}{"|":>3}")
    imprimir_lento(fr"|{"/":>2}{"\\":>2}{"/":>74}{"\\":>2}{"|":>2}")
    
    imprimir_lento(fr"|< +{">":>2}{titulo:^71}< +{">":>2}|")
    
    imprimir_lento(fr"| \{"/":>2}{"\\":>74}{"/":>2}{"|":>2}")
    imprimir_lento(f"|{"-"*77:>79}{"|":>3}")
    imprimir_lento(f"| /{"\u203e"*77}\{"|":>2}")
    imprimir_lento(fr"|/{"\\":>80}|")
    imprimir_lento(" " + "-"*81)
    
    
#  ---------------------------------------------------------------------------------
# |\                                                                               /|
# | \_____________________________________________________________________________/ |
# |  -----------------------------------------------------------------------------  |
# | / \                                                                         / \ |
# |< + >                                titulo                                 < + >|
# | \ /                                                                         \ / |
# |  -----------------------------------------------------------------------------  |
# | /‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾\ |
# |/                                                                               \|
#  ---------------------------------------------------------------------------------    


def titulo_bonito2(titulo):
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



# ------------------------------------------- A PARTIR DAQUI SÓ COLORIDO!!! --------------------------------------------
#|                                                                                                                      |
#|                                                                                                                      |        

def t60xx6_1_colorido(titulo,cortitulo, cor_da_caixa):

    imprimir_lento_cor2(" "+"-"*60+ " ", cor=cor_da_caixa)

    imprimir_lento_cor2(fr"|\{"/":>59}{"|":>}", cor=cor_da_caixa)

    imprimir_lento_cor2(fr"| \{"_"*56:^56}{"/":>}{"|":>2}", cor=cor_da_caixa)

    imprimir_lento_cor2(f"|{"-"*56:>58}{"|":>3}", cor=cor_da_caixa)

    imprimir_lento_cor2(f"|{"/":>2}{"\\":>57}{"|":>2}", cor=cor_da_caixa)

    console.print(f"[{cor_da_caixa}]|<[{cortitulo}]{titulo:^58}[/{cortitulo}]>|[/{cor_da_caixa}]")

    imprimir_lento_cor2(f"|{"\\":>2}{"/":>57}{"|":>2}", cor=cor_da_caixa)

    imprimir_lento_cor2(f"|{"-"*56:>58}{"|":>3}", cor=cor_da_caixa)

    imprimir_lento_cor2(f"| /{"\u203e"*56:^56}{"\\":>}{"|":>2}", cor=cor_da_caixa)

    imprimir_lento_cor2(f"|/{"\\":>59}{"|":>}", cor=cor_da_caixa)
    imprimir_lento_cor2(" "+"-"*60 + " ", cor=cor_da_caixa)
    print()



#  ------------------------------------------------------------
# |\                                                          /|
# | \________________________________________________________/ |
# |  --------------------------------------------------------  |
# | /                                                        \ |
# |<                          titulo                          >|
# | \                                                        / |
# |  --------------------------------------------------------  |
# | /‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾\ |
# |/                                                          \|
#  ------------------------------------------------------------





def linhas_de_resposta(x):
    console.print(x)


def caixa_respostas_80x10(resp1, cor1, resp2,cor2, resp3,cor3, resp4,cor4, resp5,cor5, resp6,cor6, resp7,cor7, resp8,cor8, cor_da_caixa):

    imprimir_lento_cor2(f" "+ "-"*80, cor=cor_da_caixa)
    imprimir_lento_cor2(f"|{"|":>81}", cor=cor_da_caixa)
    console.print(f"[{cor_da_caixa}]{"|":<4}[{cor1}]{resp1:<77}[/{cor1}][{cor_da_caixa}]{"|":>}[/{cor_da_caixa}]")
    console.print(f"[{cor_da_caixa}]{"|":<4}[{cor2}]{resp2:<77}[/{cor2}][{cor_da_caixa}]{"|":>}[/{cor_da_caixa}]")
    console.print(f"[{cor_da_caixa}]{"|":<4}[{cor3}]{resp3:<77}[/{cor3}][{cor_da_caixa}]{"|":>}[/{cor_da_caixa}]")
    console.print(f"[{cor_da_caixa}]{"|":<4}[{cor4}]{resp4:<77}[/{cor4}][{cor_da_caixa}]{"|":>}[/{cor_da_caixa}]")
    console.print(f"[{cor_da_caixa}]{"|":<4}[{cor5}]{resp5:<77}[/{cor5}][{cor_da_caixa}]{"|":>}[/{cor_da_caixa}]")
    console.print(f"[{cor_da_caixa}]{"|":<4}[{cor6}]{resp6:<77}[/{cor6}][{cor_da_caixa}]{"|":>}[/{cor_da_caixa}]")
    console.print(f"[{cor_da_caixa}]{"|":<4}[{cor7}]{resp7:<77}[/{cor7}][{cor_da_caixa}]{"|":>}[/{cor_da_caixa}]")
    console.print(f"[{cor_da_caixa}]{"|":<4}[{cor8}]{resp8:<77}[/{cor8}][{cor_da_caixa}]{"|":>}[/{cor_da_caixa}]")
    imprimir_lento_cor2(f"|{"|":>81}", cor=cor_da_caixa)
    imprimir_lento_cor2(f" "+ "-"*80, cor=cor_da_caixa)
    print()
    


#caixa_respostas_80x10("resp1","red", "resp2", "red", "resp3", "red", "resp4", "red","resp5", "red", "resp6", "red", "resp7", "red", "resp8", "red", "green")

#  --------------------------------------------------------------------------------
# |                                                                                |
# |   resp1                                                                        |
# |   resp2                                                                        |
# |   resp3                                                                        |
# |   resp4                                                                        |
# |   resp5                                                                        |
# |   resp6                                                                        |
# |   resp7                                                                        |
# |   resp8                                                                        |
# |                                                                                |
#  --------------------------------------------------------------------------------



#customizando a caixa para ser mais flexível

def popup_caixa_colorido(resp, cor, cor_da_caixa):
    imprimir_lento_cor2(f" "+ "="*80, cor=cor_da_caixa)
    imprimir_lento_cor2(f"|{"|":>81}", cor=cor_da_caixa)
    console.print(f"[{cor_da_caixa}]{"|":<4}[/{cor_da_caixa}][{cor}]{resp:^77}[/{cor}][{cor_da_caixa}]{"|":>}[/{cor_da_caixa}]")
    imprimir_lento_cor2(f"|{"|":>81}", cor=cor_da_caixa)

def teto80x10_caixa_resp_colorida(cor_da_caixa):
    
    imprimir_lento_cor2(f" "+ "-"*80, cor=cor_da_caixa)
    imprimir_lento_cor2(f"|{"|":>81}", cor=cor_da_caixa)

    #  --------------------------------------------------------------------------------
    # |                                                                                |


def teto_igualdade_80x10_caixa_resp_colorida(cor_da_caixa):
    imprimir_lento_cor2(f" "+ "="*80, cor=cor_da_caixa)
    imprimir_lento_cor2(f"|{"|":>81}", cor=cor_da_caixa)
    
#  ================================================================================
# |                                                                                |
    

def corpo80x10_caixa_resp_colorida(resp, cor, cor_da_caixa):
    console.print(f"[{cor_da_caixa}]{"|":<4}[/{cor_da_caixa}][{cor}]{resp:<77}[/{cor}][{cor_da_caixa}]{"|":>}[/{cor_da_caixa}]")

    # |   resp                                                                         |

def corpo80x10_caixa_linha_colorida(resp, cor, cor_da_caixa):
    console.print(f"[{cor_da_caixa}]{"|"}[/{cor_da_caixa}][{cor}]{resp:<77}[/{cor}][{cor_da_caixa}]{"|":>}[/{cor_da_caixa}]")


def corpo80x10_caixa_resp_colorida_central(resp, cor, cor_da_caixa):
    console.print(f"[{cor_da_caixa}]{"|":<4}[/{cor_da_caixa}][{cor}]{resp:^77}[/{cor}][{cor_da_caixa}]{"|":>}[/{cor_da_caixa}]")

    # |                                   resp                                         |
    


def fim80x10_caixa_resp_colorida(cor_da_caixa):
    imprimir_lento_cor2(f"|{"|":>81}", cor=cor_da_caixa)
    imprimir_lento_cor2(f" "+ "-"*80, cor=cor_da_caixa)

    # |                                                                                |
    #  --------------------------------------------------------------------------------
    print()










def t60xx6_2_colorido(t1,t2,cor1, cor2, cor_da_caixa):

    
    imprimir_lento_cor2(" "+"-"*60)
    imprimir_lento_cor2(fr"|\{"/":>59}{"|":>}", cor=cor_da_caixa)

    imprimir_lento_cor2(fr"| \{"_"*56:^56}{"/":>}{"|":>2}", cor=cor_da_caixa)

    imprimir_lento_cor2(f"|{"-"*56:>58}{"|":>3}", cor=cor_da_caixa)

    imprimir_lento_cor2(f"|{"/":>2}{"|":>28}{"\\":>29}{"|":>2}", cor=cor_da_caixa)

    console.print(f"[{cor_da_caixa}]|{"<":<}[{cor1}]{t1:^28}[/{cor1}][{cor_da_caixa}]{"|":<}[/{cor_da_caixa}][{cor2}]{t2:^28}[/{cor2}][{cor_da_caixa}]{">":>2}{"|":>1}[/{cor_da_caixa}]")

    imprimir_lento_cor2(f"|{"\\":>2}{"|":>28}{"/":>29}{"|":>2}", cor=cor_da_caixa)

    imprimir_lento_cor2(f"|{"-"*56:>58}{"|":>3}", cor=cor_da_caixa)

    imprimir_lento_cor2(f"| /{"\u203e"*56:^56}{"\\":>}{"|":>2}", cor=cor_da_caixa)

    imprimir_lento_cor2(f"|/{"\\":>59}{"|":>}", cor=cor_da_caixa)
    imprimir_lento_cor2(" "+"-"*60, cor=cor_da_caixa)
    print()

# ------------------------------------------------------------ 
#|\                                                          /|
#| \________________________________________________________/ |
#|  --------------------------------------------------------  |
#| /                           |                            \ |
#|<             t1             |             t2              >|
#| \                           |                            / |
#|  --------------------------------------------------------  |
#| /‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾\ |
#|/                                                          \|
# ------------------------------------------------------------ 






def titulo_2opcoes_colorido(titulo, x1, x2, cortitulo, cor_opcoes, cor_caixa):
    
    imprimir_lento_cor2(" "+"-"*62, cor=cor_caixa)
    imprimir_lento_cor2(f"|{"|":>63}",cor=cor_caixa)
    console.print(f"[{cor_caixa}]|[/{cor_caixa}][{cortitulo}]{titulo:^62}[/{cortitulo}][{cor_caixa}]{"|":>}[/{cor_caixa}]")
    imprimir_lento_cor2(f"|{"|":>63}",cor=cor_caixa)
    imprimir_lento_cor2(f"|{"-"*62}{"|":>}",cor=cor_caixa)
    imprimir_lento_cor2(f"|{"|":>31}{"|":>32}",cor=cor_caixa)
    imprimir_lento_cor2(f"|{"|":>31}{"|":>32}",cor=cor_caixa)
    console.print(f"[{cor_caixa}]|[/{cor_caixa}][{cor_opcoes}]{x1:^30}[/{cor_opcoes}][{cor_caixa}]{"|"}[/{cor_caixa}][{cor_opcoes}]{x2:^30}[/{cor_opcoes}][{cor_caixa}]{"|":>2}[/{cor_caixa}]")
    imprimir_lento_cor2(f"|{"|":>31}{"|":>32}",cor=cor_caixa)
    imprimir_lento_cor2(f"|{"|":>31}{"|":>32}",cor=cor_caixa)
    imprimir_lento_cor2(" "+"-"*62,cor=cor_caixa)
    print()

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

#titulo_2opcoes_colorido("titulo", "x1", "x2", "green3", "bold red", "bold yellow")



def titulo_3opcoes_maior_colorido(titulo,cortitulo, x1, x2, x3, cor, corcaixa):
    
    imprimir_lento_cor2(" "+"-"*122, cor=corcaixa)
    imprimir_lento_cor2(f"|{"|":>123}", cor=corcaixa)
    
    console.print(f"[{corcaixa}]|[/{corcaixa}][{cortitulo}]{titulo:^122}[/{cortitulo}][{corcaixa}]{"|":>} [/{corcaixa}]")

    imprimir_lento_cor2(f"|{"|":>123}", cor=corcaixa)
    imprimir_lento_cor2(f"|{"-"*122}{"|":>}", cor=corcaixa)
    imprimir_lento_cor2(f"|{"|":>41}{"|":>41}{"|":>41}", cor=corcaixa)
    imprimir_lento_cor2(f"|{"|":>41}{"|":>41}{"|":>41}", cor=corcaixa)

    console.print(f"[{corcaixa}]|[/{corcaixa}][{cor}]{x1:^40}[/{cor}][{corcaixa}]{"|"}[/{corcaixa}][{cor}]{x2:^40}[/{cor}][{corcaixa}]{"|"}[/{corcaixa}][{cor}]{x3:^40}[/{cor}][{corcaixa}]{"|":>}[/{corcaixa}]")
    imprimir_lento_cor2(f"|{"|":>41}{"|":>41}{"|":>41}", cor=corcaixa)

    imprimir_lento_cor2(f"|{"|":>41}{"|":>41}{"|":>41}", cor=corcaixa)
    imprimir_lento_cor2(" "+"-"*122, cor=corcaixa)
    print()


#  --------------------------------------------------------------------------------------------------------------------------
# |                                                                                                                          |
# |                                                          titulo                                                          | 
# |                                                                                                                          |
# |--------------------------------------------------------------------------------------------------------------------------|
# |                                        |                                        |                                        |
# |                                        |                                        |                                        |
# |                   x1                   |                   x2                   |                   x3                   |
# |                                        |                                        |                                        |
# |                                        |                                        |                                        |
#  --------------------------------------------------------------------------------------------------------------------------


#titulo_3opcoes_maior_colorido("titulo", "bold yellow", "x1", "x2", "x3", "bold red", "green3")




def titulo_5opcoes_colorido(titulo, cortitulo, x1, x2, x3, x4, x5, cor, corcaixa):
    
    imprimir_lento_cor2(" "+"-"*104, cor=corcaixa)
    imprimir_lento_cor2(f"|{"|":>105}", cor=corcaixa)

    console.print(f"[{corcaixa}]|[/{corcaixa}][{cortitulo}]{titulo:^104}[/{cortitulo}][{corcaixa}]{"|":>}[/{corcaixa}]")

    imprimir_lento_cor2(f"|{"|":>105}", cor=corcaixa)
    imprimir_lento_cor2(f"|{"-"*104}{"|":>}", cor=corcaixa)
    imprimir_lento_cor2(f"|{"|":>21}{"|":>21}{"|":>21}{"|":>21}{"|":>21}", cor=corcaixa)
    imprimir_lento_cor2(f"|{"|":>21}{"|":>21}{"|":>21}{"|":>21}{"|":>21}", cor=corcaixa)

    console.print(f"[{corcaixa}]|[/{corcaixa}][{cor}]{x1:^20}[/{cor}][{corcaixa}]{"|"}[/{corcaixa}][{cor}]{x2:^20}[/{cor}][{corcaixa}]{"|"}[/{corcaixa}][{cor}]{x3:^20}[/{cor}][{corcaixa}]{"|"}[/{corcaixa}][{cor}]{x4:^20}[/{cor}][{corcaixa}]{"|"}[/{corcaixa}][{cor}]{x5:^20}[/{cor}][{corcaixa}]{"|":>}[/{corcaixa}]")

    imprimir_lento_cor2(f"|{"|":>21}{"|":>21}{"|":>21}{"|":>21}{"|":>21}", cor=corcaixa)
    imprimir_lento_cor2(f"|{"|":>21}{"|":>21}{"|":>21}{"|":>21}{"|":>21}", cor=corcaixa)
    imprimir_lento_cor2(" "+"-"*104, cor=corcaixa)
    print()

#  --------------------------------------------------------------------------------------------------------
# |                                                                                                        |
# |                                                 titulo                                                 |
# |                                                                                                        |
# |--------------------------------------------------------------------------------------------------------|
# |                    |                    |                    |                    |                    |
# |                    |                    |                    |                    |                    |
# |         x1         |         x2         |         x3         |         x4         |         x5         |
# |                    |                    |                    |                    |                    |
# |                    |                    |                    |                    |                    |
#  --------------------------------------------------------------------------------------------------------



def caixa_de_escolhas_6opcoes(titulo, cortitulo, x1, x2, x3, x4, x5, x6, cor, corcaixa):
    
    imprimir_lento_cor2(" "+"-"*125, cor=corcaixa)
    imprimir_lento_cor2(f"|{"|":>126}", cor=corcaixa)

    console.print(f"[{corcaixa}]|[/{corcaixa}][{cortitulo}]{titulo:^125}[/{cortitulo}][{corcaixa}]{"|":>}[/{corcaixa}]")

    imprimir_lento_cor2(f"|{"|":>126}", cor=corcaixa)
    imprimir_lento_cor2(f"|{"-"*125}{"|":>}", cor=corcaixa)
    imprimir_lento_cor2(f"|{"|":>21}{"|":>21}{"|":>21}{"|":>21}{"|":>21}{"|":>21}", cor=corcaixa)
    imprimir_lento_cor2(f"|{"|":>21}{"|":>21}{"|":>21}{"|":>21}{"|":>21}{"|":>21}", cor=corcaixa)

    console.print(f"[{corcaixa}]|[/{corcaixa}][{cor}]{x1:^20}[/{cor}][{corcaixa}]{"|"}[/{corcaixa}][{cor}]{x2:^20}[/{cor}][{corcaixa}]{"|"}[/{corcaixa}][{cor}]{x3:^20}[/{cor}][{corcaixa}]{"|"}[/{corcaixa}][{cor}]{x4:^20}[/{cor}][{corcaixa}]{"|"}[/{corcaixa}][{cor}]{x5:^20}[/{cor}][{corcaixa}]{"|"}[/{corcaixa}][{cor}]{x6:^20}[/{cor}][{corcaixa}]{"|":>}[/{corcaixa}]")

    imprimir_lento_cor2(f"|{"|":>21}{"|":>21}{"|":>21}{"|":>21}{"|":>21}{"|":>21}", cor=corcaixa)
    imprimir_lento_cor2(f"|{"|":>21}{"|":>21}{"|":>21}{"|":>21}{"|":>21}{"|":>21}", cor=corcaixa)
    imprimir_lento_cor2(" "+"-"*125, cor=corcaixa)
    print()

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



#===========================================================Pixel Arts=============================================================



def pixel_art_onibus(Nome):
    
    imprimir_lento(f" "+ "-"*81)
    
    imprimir_lento(f"|{"|":>82}")
    
    imprimir_lento(f"|{"-"*14:>17}{"-"*14:>18}{"-"*14:>18}{"-"*9:>23}{"--":>5}{"|":>}")
    
    imprimir_lento(f"|{"|":>3}{"|":>15}{"|":>3}{"|":>15}{"|":>3}{"|":>15}{"|":>13}{"|"}{"\u203e"*3}{"|":>}{"\u203e"*3}{"|":>}{"|"}{"|":>2}{"|":>3}")
    
    imprimir_lento(f"|{"|":>3}{"|":>15}{"|":>3}{"|":>15}{"|":>3}{"|":>15}{"|":>13}{"|"}{"|":>4}{"|":>4}{"|"}{"|":>2}{"|":>3}")
    
    imprimir_lento(f"|{"|":>3}{"_"*14:>}{"|":>}{"|":>3}{"_"*14:>}{"|":>}{"|":>3}{"_"*14:>}{"|":>}{"|":>13}{"|"}{"|":>4}{"|":>4}{"|"}{"|":>2}{"|":>3}")
    
    imprimir_lento(f"|{"___":>11}{"___":>50}{"|":>6}{"|"}{"___"}{"|":>}{"___"}{"|":>}{"|"}{"--":>4}{"|":>}")
    
    imprimir_lento(f"|{"/":>7}{"_":>3}{"\\":>3}{"/":>44}{"_":>3}{"\\":>3}{"|":>4}{"|":>10}{"|":>5}")
    
    imprimir_lento(f"|{"|":>6}{"|":>2}{"|":>4}{"|":>2}{Nome:^41}{"|":>}{"|":>2}{"|":>4}{"|":>2}{"|":>3}{"|":>10}{"|":>5}")
    
    imprimir_lento(f" -----{"|":>}{"|":>2}{"_":>2}{"|":>2}{"|":>2}{"-"*41}{"|":>}{"|":>2}{"_":>2}{"|":>2}{"|":>2}--{"|":>}{"_________":>}{"|":>}----")
    
    imprimir_lento(f"{"\\":>8}{"___":>4}{"/":>2}{"\\":>44}{"___":>4}{"/":>2}")
    
#  ---------------------------------------------------------------------------------
# |                                                                                 |
# |   --------------    --------------    --------------              ---------   --|
# |  |              |  |              |  |              |            ||‾‾‾|‾‾‾|| |  |
# |  |              |  |              |  |              |            ||   |   || |  |
# |  |______________|  |______________|  |______________|            ||   |   || |  |
# |        ___                                               ___     ||___|___||  --|
# |      /  _  \                                           /  _  \   |         |    |
# |     | |   | |                 Linha A                 | |   | |  |         |    |
#  -----| | _ | |-----------------------------------------| | _ | |--|_________|----
#        \ ___ /                                           \ ___ /
    

def pixel_art_onibus_andando1(Nome):
    
    imprimir_lento(f" "+ "-"*81)
    
    imprimir_lento(f"|{"|":>82}")
    
    imprimir_lento(f"|{"-"*14:>17}{"-"*14:>18}{"-"*14:>18}{"-"*9:>23}{"--":>5}{"|":>}")
    
    imprimir_lento(f"|{"|":>3}{"|":>15}{"|":>3}{"|":>15}{"|":>3}{"|":>15}{"|":>13}{"|"}{"\u203e"*3}{"|":>}{"\u203e"*3}{"|":>}{"|"}{"|":>2}{"|":>3}")
    
    imprimir_lento(f"|{"|":>3}{"|":>15}{"|":>3}{"|":>15}{"|":>3}{"|":>15}{"|":>13}{"|"}{"|":>4}{"|":>4}{"|"}{"|":>2}{"|":>3}")
    
    imprimir_lento(f"|{"|":>3}{"_"*14:>}{"|":>}{"|":>3}{"_"*14:>}{"|":>}{"|":>3}{"_"*14:>}{"|":>}{"|":>13}{"|"}{"|":>4}{"|":>4}{"|"}{"|":>2}{"|":>3}")
    
    imprimir_lento(f"|{"⟋":>11}{"‾‾‾":>4}{"\\":>2}{"⟋":>42}{"‾‾‾":>4}{"\\":>2}{"|":>2}{"|"}{"___"}{"|":>}{"___"}{"|":>}{"|"}{"--":>4}{"|":>}")
    
    imprimir_lento(f"|{"⟋":>9}{"⟋":>3}{"‾\\":>3}{"\\":>3}{"⟋":>39}{"⟋":>3}{"‾\\":>3}{"\\":>3}{"|":>}{"|":>10}{"|":>5}")
    
    imprimir_lento(f"|{"⟋":>7}{"⟋":>3}{"⟋":>4}{"⟋":>3}{Nome:^37}{"⟋":>}{"⟋":>3}{"⟋":>4}{"⟋":>3}{"|":>2}{"|":>10}{"|":>5}")
    
    imprimir_lento(f" -----{"\\":>}{"\\":>3}{"__⟋":>3}{"⟋":>3}{"-"*38}{"\\":>}{"\\":>3}{"__⟋":>3}{"⟋":>3}---{"|":>}{"_________":>}{"|":>}----")
    
    imprimir_lento(f"{"\\":>8}{"___":>4}{"⟋":>2}{"\\":>42}{"___":>4}{"⟋":>2}")
    
#  ---------------------------------------------------------------------------------
# |                                                                                 |
# |   --------------    --------------    --------------               ---------   --|
# |  |              |  |              |  |              |             ||‾‾‾|‾‾‾|| |  |
# |  |              |  |              |  |              |             ||   |   || |  |
# |  |______________|  |______________|  |______________|             ||   |   || |  |
# |          ⟋ ‾‾‾ \                                         ⟋ ‾‾‾ \ ||___|___||  --|
# |        ⟋  ⟋ ‾\  \                                      ⟋  ⟋ ‾\  \|         |    |
# |      ⟋  ⟋   ⟋  ⟋                Nome                ⟋  ⟋   ⟋  ⟋ |         |    |
#  -----\  \__⟋  ⟋--------------------------------------\  \__⟋  ⟋---|_________|----
#        \ ___ ⟋                                         \ ___ ⟋


def pixel_art_onibus_andando2(Nome):
    
    imprimir_lento(f" "+ "-"*81)
    
    imprimir_lento(f"|{"|":>82}")
    
    imprimir_lento(f"|{"-"*14:>17}{"-"*14:>18}{"-"*14:>18}{"-"*9:>23}{"--":>5}{"|":>}")
    
    imprimir_lento(f"|{"|":>3}{"|":>15}{"|":>3}{"|":>15}{"|":>3}{"|":>15}{"|":>13}{"|"}{"\u203e"*3}{"|":>}{"\u203e"*3}{"|":>}{"|"}{"|":>2}{"|":>3}")
    
    imprimir_lento(f"|{"|":>3}{"|":>15}{"|":>3}{"|":>15}{"|":>3}{"|":>15}{"|":>13}{"|"}{"|":>4}{"|":>4}{"|"}{"|":>2}{"|":>3}")
    
    imprimir_lento(f"|{"|":>3}{"_"*14:>}{"|":>}{"|":>3}{"_"*14:>}{"|":>}{"|":>3}{"_"*14:>}{"|":>}{"|":>13}{"|"}{"|":>4}{"|":>4}{"|"}{"|":>2}{"|":>3}")
    
    imprimir_lento(f"|{"|":>67}{"|"}{"___"}{"|":>}{"___"}{"|":>}{"|"}{"--":>4}{"|":>}")
    
    imprimir_lento(f"|{"_______":>13}{"_______":>50}{"|":>4}{"|":>10}{"|":>5}")
    
    imprimir_lento(f"|{"/":>5}{"___":>6}{"\\":>4}{Nome:^39}{"/":>}{"___":>6}{"\\":>4}{"|":>2}{"|":>10}{"|":>5}")
    
    imprimir_lento(f" ---{"|":>}{"|":>3}{"___":>4}{"|":>2}{"|":>3}{"-"*37}{"|":>}{"|":>3}{"___":>4}{"|":>2}{"|":>3}{"|"}{"_________":>}{"|":>}----")
    
    imprimir_lento(f"{"\\":>6}{"_______":>8}{"/":>2}{"\\":>40}{"_______":>8}{"/":>2}")
    
#  ---------------------------------------------------------------------------------
# |                                                                                 |
# |   --------------    --------------    --------------              ---------   --|
# |  |              |  |              |  |              |            ||‾‾‾|‾‾‾|| |  |
# |  |              |  |              |  |              |            ||   |   || |  |
# |  |______________|  |______________|  |______________|            ||   |   || |  |
# |                                                                  ||___|___||  --|
# |      _______                                           _______   |         |    |
# |    /   ___   \                 Nome                  /   ___   \ |         |    |
#  ---|  | ___ |  |-------------------------------------|  | ___ |  ||_________|----
#      \ _______ /                                       \ _______ /
  
#
#                               ⟋ ‾‾ \
#    _______                 ⟋        \
#  /         \            ⟋          ⟋ 
# |           |          \        ⟋   
#  \ _______ /            \     ⟋   
#                           ‾‾‾


def pixel_art_onibus_print(Nome, onibus):

    print()
    
    print(f"        ", "-"*81)
    
    print(f"        |{onibus:^81}{"|":>}")
    
    print(f"        |{"-"*14:>17}{"-"*14:>18}{"-"*14:>18}{"-"*9:>23}{"--":>5}{"|":>}")
    
    print(f"        |{"|":>3}{"|":>15}{"|":>3}{"|":>15}{"|":>3}{"|":>15}{"|":>13}{"|"}{"\u203e"*3}{"|":>}{"\u203e"*3}{"|":>}{"|"}{"|":>2}{"|":>3}")
    
    print(f"        |{"|":>3}{"|":>15}{"|":>3}{"|":>15}{"|":>3}{"|":>15}{"|":>13}{"|"}{"|":>4}{"|":>4}{"|"}{"|":>2}{"|":>3}")
    
    print(f"        |{"|":>3}{"_"*14:>}{"|":>}{"|":>3}{"_"*14:>}{"|":>}{"|":>3}{"_"*14:>}{"|":>}{"|":>13}{"|"}{"|":>4}{"|":>4}{"|"}{"|":>2}{"|":>3}")
    
    print(f"        |{"___":>11}{"___":>50}{"|":>6}{"|"}{"___"}{"|":>}{"___"}{"|":>}{"|"}{"--":>4}{"|":>}")
    
    print(f"        |{"/":>7}{"_":>3}{"\\":>3}{"/":>44}{"_":>3}{"\\":>3}{"|":>4}{"|":>10}{"|":>5}")
    
    print(f"        |{"|":>6}{"|":>2}{"|":>4}{"|":>2}{Nome:^41}{"|":>}{"|":>2}{"|":>4}{"|":>2}{"|":>3}{"|":>10}{"|":>5}")
    
    print(f"         -----{"|":>}{"|":>2}{"_":>2}{"|":>2}{"|":>2}{"-"*41}{"|":>}{"|":>2}{"_":>2}{"|":>2}{"|":>2}--{"|":>}{"_________":>}{"|":>}----")
    
    print(f"-------------{"\\":>3}{"___":>4}{"/":>2}{"----------------":>23}{"--------":>20}{"\\":>}{"___":>4}{"/":>2}{"----------------":>24}")

    print()
    print(f"-"*101)

    
#          ---------------------------------------------------------------------------------
#         |                                     onibus                                      |
#         |   --------------    --------------    --------------              ---------   --|
#         |  |              |  |              |  |              |            ||‾‾‾|‾‾‾|| |  |
#         |  |              |  |              |  |              |            ||   |   || |  |
#         |  |______________|  |______________|  |______________|            ||   |   || |  |
#         |        ___                                               ___     ||___|___||  --|
#         |      /  _  \                                           /  _  \   |         |    |
#         |     | |   | |                  Nome                   | |   | |  |         |    |
#          -----| | _ | |-----------------------------------------| | _ | |--|_________|----
# -------------  \ ___ /       ----------------            --------\ ___ /        ----------------

# -----------------------------------------------------------------------------------------------------
    


def pixel_art_onibus_andando1_print(Nome, onibus):

    print()
    
    print(f"        ", "-"*81)
    
    print(f"        |{onibus:^81}{"|":>}")
    
    print(f"        |{"-"*14:>17}{"-"*14:>18}{"-"*14:>18}{"-"*9:>23}{"--":>5}{"|":>}")
    
    print(f"        |{"|":>3}{"|":>15}{"|":>3}{"|":>15}{"|":>3}{"|":>15}{"|":>13}{"|"}{"\u203e"*3}{"|":>}{"\u203e"*3}{"|":>}{"|"}{"|":>2}{"|":>3}")
    
    print(f"        |{"|":>3}{"|":>15}{"|":>3}{"|":>15}{"|":>3}{"|":>15}{"|":>13}{"|"}{"|":>4}{"|":>4}{"|"}{"|":>2}{"|":>3}")
    
    print(f"        |{"|":>3}{"_"*14:>}{"|":>}{"|":>3}{"_"*14:>}{"|":>}{"|":>3}{"_"*14:>}{"|":>}{"|":>13}{"|"}{"|":>4}{"|":>4}{"|"}{"|":>2}{"|":>3}")
    
    print(f"        |{"⟋":>11}{"‾‾‾":>4}{"\\":>2}{"⟋":>42}{"‾‾‾":>4}{"\\":>2}{"|":>2}{"|"}{"___"}{"|":>}{"___"}{"|":>}{"|"}{"--":>4}{"|":>}")
    
    print(f"        |{"⟋":>9}{"⟋":>3}{"‾\\":>3}{"\\":>3}{"⟋":>39}{"⟋":>3}{"‾\\":>3}{"\\":>3}{"|":>}{"|":>10}{"|":>5}")
    
    print(f"        |{"⟋":>7}{"⟋":>3}{"⟋":>4}{"⟋":>3}{Nome:^37}{"⟋":>}{"⟋":>3}{"⟋":>4}{"⟋":>3}{"|":>2}{"|":>10}{"|":>5}")
    
    print(f"         -----{"\\":>}{"\\":>3}{"__⟋":>3}{"⟋":>3}{"-"*38}{"\\":>}{"\\":>3}{"__⟋":>3}{"⟋":>3}---{"|":>}{"_________":>}{"|":>}----")
    
    print(f"{"-----":>15}{"\\":>}{"___":>4}{"⟋":>2}{"-----"}{"----------------":>28}{"\\":>9}{"___":>4}{"⟋":>2}{"------------"}{"----------":>19}")

    print()
    print(f"-"*101)



    
#          ---------------------------------------------------------------------------------
#         |                                     onibus                                      |
#         |   --------------    --------------    --------------              ---------   --|
#         |  |              |  |              |  |              |            ||‾‾‾|‾‾‾|| |  |
#         |  |              |  |              |  |              |            ||   |   || |  |
#         |  |______________|  |______________|  |______________|            ||   |   || |  |
#         |          ⟋ ‾‾‾ \                                         ⟋ ‾‾‾ \ ||___|___||  --|
#         |        ⟋  ⟋ ‾\  \                                      ⟋  ⟋ ‾\  \|         |    |
#         |      ⟋  ⟋   ⟋  ⟋                Nome                 ⟋  ⟋   ⟋  ⟋|         |    |
#          -----\  \__⟋  ⟋--------------------------------------\  \__⟋  ⟋---|_________|----
#           -----\ ___ ⟋-----            ----------------        \ ___ ⟋------------         ----------

# -----------------------------------------------------------------------------------------------------

def pixel_art_onibus_andando2_print(Nome, onibus):

    print()
    
    print(f"        ", "-"*81)
    
    print(f"        |{onibus:^74}{"|":>}")
    
    print(f"        |{"-"*14:>17}{"-"*14:>18}{"-"*14:>18}{"-"*9:>23}{"--":>5}{"|":>}")
    
    print(f"        |{"|":>3}{"|":>15}{"|":>3}{"|":>15}{"|":>3}{"|":>15}{"|":>13}{"|"}{"\u203e"*3}{"|":>}{"\u203e"*3}{"|":>}{"|"}{"|":>2}{"|":>3}")
    
    print(f"        |{"|":>3}{"|":>15}{"|":>3}{"|":>15}{"|":>3}{"|":>15}{"|":>13}{"|"}{"|":>4}{"|":>4}{"|"}{"|":>2}{"|":>3}")
    
    print(f"        |{"|":>3}{"_"*14:>}{"|":>}{"|":>3}{"_"*14:>}{"|":>}{"|":>3}{"_"*14:>}{"|":>}{"|":>13}{"|"}{"|":>4}{"|":>4}{"|"}{"|":>2}{"|":>3}")
    
    print(f"        |{"|":>67}{"|"}{"___"}{"|":>}{"___"}{"|":>}{"|"}{"--":>4}{"|":>}")
    
    print(f"        |{"_______":>13}{"_______":>50}{"|":>4}{"|":>10}{"|":>5}")
    
    print(f"        |{"/":>5}{"___":>6}{"\\":>4}{Nome:^39}{"/":>}{"___":>6}{"\\":>4}{"|":>2}{"|":>10}{"|":>5}")
    
    print(f"         ---{"|":>}{"|":>3}{"___":>4}{"|":>2}{"|":>3}{"-"*37}{"|":>}{"|":>3}{"___":>4}{"|":>2}{"|":>3}{"|"}{"_________":>}{"|":>}----")
    
    print(f"----    {"\\":>6}{"_______":>8}{"/":>2}{"-----------":>}{"----------------":>27}{"\\":>2}{"_______":>8}{"/":>2}{"----------------":>18}")

    print()
    print(f"-"*101)

    
#          ---------------------------------------------------------------------------------
#         |                                     onibus                                      |
#         |   --------------    --------------    --------------              ---------   --|
#         |  |              |  |              |  |              |            ||‾‾‾|‾‾‾|| |  |
#         |  |              |  |              |  |              |            ||   |   || |  |
#         |  |______________|  |______________|  |______________|            ||   |   || |  |
#         |                                                                  ||___|___||  --|
#         |      _______                                           _______   |         |    |
#         |    /   ___   \                 Nome                  /   ___   \ |         |    |
#          ---|  | ___ |  |-------------------------------------|  | ___ |  ||_________|----
# ----         \ _______ /-----------           ---------------- \ _______ /  ----------------

# -----------------------------------------------------------------------------------------------------


def pixel_art_onibus_porta_aberta_print(Nome, onibus):

    print()
    
    print(f"        ", "-"*81)
    
    print(f"        |{onibus:^81}{"|":>}")
    
    print(f"        |{"-"*14:>17}{"-"*14:>18}{"-"*14:>18}{"-"*9:>23}{"--":>5}{"|":>}")
    
    print(f"        |{"|":>3}{"|":>15}{"|":>3}{"|":>15}{"|":>3}{"|":>15}{"|":>13}{"|":>10}{"|":>2}{"|":>3}")
    
    print(f"        |{"|":>3}{"|":>15}{"|":>3}{"|":>15}{"|":>3}{"|":>15}{"|":>13}{"|":>10}{"|":>2}{"|":>3}")
    
    print(f"        |{"|":>3}{"_"*14:>}{"|":>}{"|":>3}{"_"*14:>}{"|":>}{"|":>3}{"_"*14:>}{"|":>}{"|":>13}{"|":>10}{"|":>2}{"|":>3}")
    
    print(f"        |{"___":>11}{"___":>50}{"|":>6}{"|":>10}{"--":>4}{"|":>}")
    
    print(f"        |{"/":>7}{"_":>3}{"\\":>3}{"/":>44}{"_":>3}{"\\":>3}{"|":>4}{"|":>10}{"|":>5}")
    
    print(f"        |{"|":>6}{"|":>2}{"|":>4}{"|":>2}{Nome:^41}{"|":>}{"|":>2}{"|":>4}{"|":>2}{"|":>3}{"|":>10}{"|":>5}")
    
    print(f"         -----{"|":>}{"|":>2}{"_":>2}{"|":>2}{"|":>2}{"-"*41}{"|":>}{"|":>2}{"_":>2}{"|":>2}{"|":>2}--{"|":>}{"_________":>}{"|":>}----")
    
    print(f"-------------{"\\":>3}{"___":>4}{"/":>2}{"----------------":>23}{"--------":>20}{"\\":>}{"___":>4}{"/":>2}{"----------------":>24}")

    print()
    print(f"-"*101)

    
#          ---------------------------------------------------------------------------------
#         |                                     onibus                                      |
#         |   --------------    --------------    --------------              ---------   --|
#         |  |              |  |              |  |              |            |         | |  |
#         |  |              |  |              |  |              |            |         | |  |
#         |  |______________|  |______________|  |______________|            |         | |  |
#         |        ___                                               ___     |         |  --|
#         |      /  _  \                                           /  _  \   |         |    |
#         |     | |   | |                  Nome                   | |   | |  |         |    |
#          -----| | _ | |-----------------------------------------| | _ | |--|_________|----
# -------------  \ ___ /       ----------------            --------\ ___ /        ----------------

# -----------------------------------------------------------------------------------------------------


def pixel_art_onibus_garagem(Nome, onibus):

    print()
    
    print(f"        ", "-"*81)
    
    print(f"        |{onibus:^68}{"GARAGEM"}{"|":>7}")
    
    print(f"        |{"-"*14:>17}{"-"*14:>18}{"-"*14:>18}{"-"*9:>23}{"--":>5}{"|":>}")
    
    print(f"        |{"|":>3}{"|":>15}{"|":>3}{"|":>15}{"|":>3}{"|":>15}{"|":>13}{"|"}{"\u203e"*3}{"|":>}{"\u203e"*3}{"|":>}{"|"}{"|":>2}{"|":>3}")
    
    print(f"        |{"|":>3}{"|":>15}{"|":>3}{"|":>15}{"|":>3}{"|":>15}{"|":>13}{"|"}{"|":>4}{"|":>4}{"|"}{"|":>2}{"|":>3}")
    
    print(f"        |{"|":>3}{"_"*14:>}{"|":>}{"|":>3}{"_"*14:>}{"|":>}{"|":>3}{"_"*14:>}{"|":>}{"|":>13}{"|"}{"|":>4}{"|":>4}{"|"}{"|":>2}{"|":>3}")
    
    print(f"        |{"___":>11}{"___":>50}{"|":>6}{"|"}{"___"}{"|":>}{"___"}{"|":>}{"|"}{"--":>4}{"|":>}")
    
    print(f"        |{"/":>7}{"_":>3}{"\\":>3}{"/":>44}{"_":>3}{"\\":>3}{"|":>4}{"|":>10}{"|":>5}")
    
    print(f"        |{"|":>6}{"|":>2}{"|":>4}{"|":>2}{Nome:^41}{"|":>}{"|":>2}{"|":>4}{"|":>2}{"|":>3}{"|":>10}{"|":>5}")
    
    print(f"         -----{"|":>}{"|":>2}{"_":>2}{"|":>2}{"|":>2}{"-"*41}{"|":>}{"|":>2}{"_":>2}{"|":>2}{"|":>2}--{"|":>}{"_________":>}{"|":>}----")
    
    print(f"-------------{"\\":>3}{"___":>4}{"/":>2}{"----------------":>23}{"--------":>20}{"\\":>}{"___":>4}{"/":>2}{"----------------":>24}")

    print()
    print(f"-"*101)


#          ---------------------------------------------------------------------------------
#         |                               onibus                               GARAGEM      |
#         |   --------------    --------------    --------------              ---------   --|
#         |  |              |  |              |  |              |            ||‾‾‾|‾‾‾|| |  |
#         |  |              |  |              |  |              |            ||   |   || |  |
#         |  |______________|  |______________|  |______________|            ||   |   || |  |
#         |        ___                                               ___     ||___|___||  --|
#         |      /  _  \                                           /  _  \   |         |    |
#         |     | |   | |                  Nome                   | |   | |  |         |    |
#          -----| | _ | |-----------------------------------------| | _ | |--|_________|----
# -------------  \ ___ /       ----------------            --------\ ___ /        ----------------

# -----------------------------------------------------------------------------------------------------

def pixel_art_onibus_andando1_garagem(Nome, onibus):

    print()
    
    print(f"        ", "-"*81)
    
    print(f"        |{onibus:^68}{"GARAGEM"}{"|":>7}")
    
    print(f"        |{"-"*14:>17}{"-"*14:>18}{"-"*14:>18}{"-"*9:>23}{"--":>5}{"|":>}")
    
    print(f"        |{"|":>3}{"|":>15}{"|":>3}{"|":>15}{"|":>3}{"|":>15}{"|":>13}{"|"}{"\u203e"*3}{"|":>}{"\u203e"*3}{"|":>}{"|"}{"|":>2}{"|":>3}")
    
    print(f"        |{"|":>3}{"|":>15}{"|":>3}{"|":>15}{"|":>3}{"|":>15}{"|":>13}{"|"}{"|":>4}{"|":>4}{"|"}{"|":>2}{"|":>3}")
    
    print(f"        |{"|":>3}{"_"*14:>}{"|":>}{"|":>3}{"_"*14:>}{"|":>}{"|":>3}{"_"*14:>}{"|":>}{"|":>13}{"|"}{"|":>4}{"|":>4}{"|"}{"|":>2}{"|":>3}")
    
    print(f"        |{"⟋":>11}{"‾‾‾":>4}{"\\":>2}{"⟋":>42}{"‾‾‾":>4}{"\\":>2}{"|":>2}{"|"}{"___"}{"|":>}{"___"}{"|":>}{"|"}{"--":>4}{"|":>}")
    
    print(f"        |{"⟋":>9}{"⟋":>3}{"‾\\":>3}{"\\":>3}{"⟋":>39}{"⟋":>3}{"‾\\":>3}{"\\":>3}{"|":>}{"|":>10}{"|":>5}")
    
    print(f"        |{"⟋":>7}{"⟋":>3}{"⟋":>4}{"⟋":>3}{Nome:^37}{"⟋":>}{"⟋":>3}{"⟋":>4}{"⟋":>3}{"|":>2}{"|":>10}{"|":>5}")
    
    print(f"         -----{"\\":>}{"\\":>3}{"__⟋":>3}{"⟋":>3}{"-"*38}{"\\":>}{"\\":>3}{"__⟋":>3}{"⟋":>3}---{"|":>}{"_________":>}{"|":>}----")
    
    print(f"{"-----":>15}{"\\":>}{"___":>4}{"⟋":>2}{"-----"}{"----------------":>28}{"\\":>9}{"___":>4}{"⟋":>2}{"------------"}{"----------":>19}")

    print()
    print(f"-"*101)


    
#          ---------------------------------------------------------------------------------
#         |                               onibus                               GARAGEM|
#         |   --------------    --------------    --------------              ---------   --|
#         |  |              |  |              |  |              |            ||‾‾‾|‾‾‾|| |  |
#         |  |              |  |              |  |              |            ||   |   || |  |
#         |  |______________|  |______________|  |______________|            ||   |   || |  |
#         |          ⟋ ‾‾‾ \                                         ⟋ ‾‾‾ \ ||___|___||  --|
#         |        ⟋  ⟋ ‾\  \                                      ⟋  ⟋ ‾\  \|         |    |
#         |      ⟋  ⟋   ⟋  ⟋                Nome                 ⟋  ⟋   ⟋  ⟋|         |    |
#          -----\  \__⟋  ⟋--------------------------------------\  \__⟋  ⟋---|_________|----
#           -----\ ___ ⟋-----            ----------------        \ ___ ⟋------------         ----------

# -----------------------------------------------------------------------------------------------------

def pixel_art_onibus_andando2_garagem(Nome, onibus):

    print()
    
    print(f"        ", "-"*81)
    
    print(f"        |{onibus:^68}{"GARAGEM"}{"|":>7}")
    
    print(f"        |{"-"*14:>17}{"-"*14:>18}{"-"*14:>18}{"-"*9:>23}{"--":>5}{"|":>}")
    
    print(f"        |{"|":>3}{"|":>15}{"|":>3}{"|":>15}{"|":>3}{"|":>15}{"|":>13}{"|"}{"\u203e"*3}{"|":>}{"\u203e"*3}{"|":>}{"|"}{"|":>2}{"|":>3}")
    
    print(f"        |{"|":>3}{"|":>15}{"|":>3}{"|":>15}{"|":>3}{"|":>15}{"|":>13}{"|"}{"|":>4}{"|":>4}{"|"}{"|":>2}{"|":>3}")
    
    print(f"        |{"|":>3}{"_"*14:>}{"|":>}{"|":>3}{"_"*14:>}{"|":>}{"|":>3}{"_"*14:>}{"|":>}{"|":>13}{"|"}{"|":>4}{"|":>4}{"|"}{"|":>2}{"|":>3}")
    
    print(f"        |{"|":>67}{"|"}{"___"}{"|":>}{"___"}{"|":>}{"|"}{"--":>4}{"|":>}")
    
    print(f"        |{"_______":>13}{"_______":>50}{"|":>4}{"|":>10}{"|":>5}")
    
    print(f"        |{"/":>5}{"___":>6}{"\\":>4}{Nome:^39}{"/":>}{"___":>6}{"\\":>4}{"|":>2}{"|":>10}{"|":>5}")
    
    print(f"         ---{"|":>}{"|":>3}{"___":>4}{"|":>2}{"|":>3}{"-"*37}{"|":>}{"|":>3}{"___":>4}{"|":>2}{"|":>3}{"|"}{"_________":>}{"|":>}----")
    
    print(f"----    {"\\":>6}{"_______":>8}{"/":>2}{"-----------":>}{"----------------":>27}{"\\":>2}{"_______":>8}{"/":>2}{"----------------":>18}")

    print()
    print(f"-"*101)

#          ---------------------------------------------------------------------------------
#         |                               onibus                               GARAGEM      |
#         |   --------------    --------------    --------------              ---------   --|
#         |  |              |  |              |  |              |            ||‾‾‾|‾‾‾|| |  |
#         |  |              |  |              |  |              |            ||   |   || |  |
#         |  |______________|  |______________|  |______________|            ||   |   || |  |
#         |                                                                  ||___|___||  --|
#         |      _______                                           _______   |         |    |
#         |    /   ___   \                 Nome                  /   ___   \ |         |    |
#          ---|  | ___ |  |-------------------------------------|  | ___ |  ||_________|----
# ----         \ _______ /-----------           ---------------- \ _______ /  ----------------

# -----------------------------------------------------------------------------------------------------

def caixa_de_escolhas_8opcoes(titulo, x1, x2, x3, x4, x5, x6, x7, x8):
    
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

    print()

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

