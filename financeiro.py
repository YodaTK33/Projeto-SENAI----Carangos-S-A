def financeiro():  
    import math
    import json
    import interfaces
    import utils
    despesas = {}


    interfaces.caixa_2op(
        "O que você deseja?",
        "1- CRUD de Despesas",
        "2- Menu de Gestão Financeira"
          )
    
    try:
        opcao = utils.opcoes_de_escolha("Escolha uma opção: ",2, 1)
    except ValueError:
        print("Digite apenas números")


    else:
        match opcao:

            case 1:                    

                interfaces.caixa_4op("CRUD de despesas",
                                     "1- Cadastrar despesa",
                                     "2- Listar despesa",
                                     "3- Atualizar despesa",
                                     "4- Deletar despesa"
                                     )
                
                while True:               
                    try:
                        op = utils.opcoes_de_escolha("Escolha uma opção: ",4, 1)
                        break
                    except ValueError:
                        print("Digite apenas números")
                    
                match op:                            
                    case 1:                                
                        while True:
                            
                                despesa = input("Digite o nome da despesa: ").upper()

                                if despesa.isalpha():
                                    break
                            
                                print("Digite apenas letras")

                        while True:
                            try:
                                valor = float(input("Digite o valor da despesa: "))

                                if valor <= 0:                                                                    
                                    print("Digite um valor maior que zero")
                                    continue

                                break
                            except ValueError:
                                        print("Digite um valor válido")

                        despesas[despesa] = valor

                        print(despesas)
                        print("Despesa cadastrada")
financeiro()
    























    # interfaces.caixa_8op_maior(
    #             "FINANCEIRO",
    #             "1. Despesas Fixas",
    #             "2. Custo de Insumos",
    #             "3. Custo Unitário Ideal",
    #             "4. Preço de Venda",
    #             "5. Custo Unitário Real",
    #             "6. Receita, Custos e Lucro",
    #             "7. Ponto de Equilíbrio",
    #             "8. Voltar"
    #         )
    # opcao= utils.opcoes_de_escolha("Escolha uma opção: ", 8,1)
    
    # match opcao:
    #     case 1:


        


         
         




