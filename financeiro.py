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
                while True:                    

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

                        
                        
                        case 2:
                            
                            if not despesas:
                                print("Não existem despesas cadastradas")
                                continue
                            for nome, valor in despesas.items():
                                print(f"\nNome: {nome}")
                                print(f"Valor: R${valor: .2f}")



                        case 3:
                              if not despesas:
                                   print("Não existem despesas cadastradas")
                                   continue
                              while True:
                                   nome = input("Digite  nome da despesa: ")
                                   if not nome.replace(" ", "").isalpha():
                                        print("Digite apenas letras")
                                        continue
                                                                          

                                   if nome not in despesas:
                                        print("Despesa não encontrada")
                                        continue

                                   break
                              
                              while True:
                                   
                                   interfaces.caixa_2op(
                                        " ",
                                        "1- Atualizar nome",
                                        "2- Atualizar valor"
                                   )                                   
                                    
                                   try:
                                        opcao = utils.opcoes_de_escolha("Escolha uma opção: ", 2, 1)
                                   except ValueError:
                                    print("Digite apenas números")
                                    continue

                                   if 1 in opcao:
                                        novo_nome = input("Digite um novo nome: ")
                                        despesas[nome]["nome"] = novo_nome
                                        continue

                                   elif 2 in opcao:
                                        novo_valor = float(input("Digite o novo valor: "))
                                        despesas[valor]["valor"] = novo_valor
                                        continue
                        case 4:
                              if not despesas:
                                   print("Nenhuma despesa cadastrada")
                                   continue
                              while True:
                                   
                                   try:
                                        nome = print("Digite o nome da despesa: ")
                                   except ValueError:
                                        print("Digite apenas letras")
                        
                                        if nome not in despesas:
                                             print("Despesa não encontrada")
                                             continue

                                        del despesas[nome]

                                        print("Despesa excluída")

                                        
                              
                        




                                   

                                   

                                

                                   
                                   
                            


    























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