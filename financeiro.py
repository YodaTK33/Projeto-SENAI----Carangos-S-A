def financeiro():  
    import math
    import json
    import interfaces
    import utils
    despesas = {}


    interfaces.caixa_8op_maior(
                "FINANCEIRO",
                "1. Despesas Fixas",
                "2. Custo de Insumos",
                "3. Custo Unitário Ideal",
                "4. Preço de Venda",
                "5. Custo Unitário Real",
                "6. Receita, Custos e Lucro",
                "7. Ponto de Equilíbrio",
                "8. Voltar"
            )
    opcao= utils.opcoes_de_escolha("Escolha uma opção: ", 8,1)

    while True:        
        if "1" in opcao:
            try:
                nome_despesa= input("Digite o nome da despesa: ")
            except:
                print("O nome deve ter apenas letras")

        while True:
            try:
                valor= input("Digite o valor da despesa: ")
            except:
                print("O valor deve ter apenas números")

            print("")

            

        


         
         




