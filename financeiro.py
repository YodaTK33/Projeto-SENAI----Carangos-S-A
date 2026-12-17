def financeiro():  
    import math
    import json
    import interfaces
    import utils
    despesas = {}

    while True:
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

                        interfaces.caixa_5op("CRUD de despesas",
                                            "1- Cadastrar despesa",
                                            "2- Listar despesa",
                                            "3- Atualizar despesa",
                                            "4- Deletar despesa",
                                            "5- Voltar"
                                            )
                        
                        while True:               
                            try:
                                op = utils.opcoes_de_escolha("Escolha uma opção: ",5, 1)
                                break
                            except ValueError:

                                print("Digite apenas números")
                            
                        match op:                            
                            case 1:                                
                                while True:
                                    
                                        despesa = input("Digite o nome da despesa: ").upper()
                                        if despesa in despesas:
                                            
                                            print("Essa despesa já existe")
                                            continue

                                        if despesa.replace(" ", "").isalpha():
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
                                    
                                    nome = input("Digite  nome da despesa: ").upper()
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
                                    while True:                                                                       
                                            try:
                                                opcao = utils.opcoes_de_escolha("Escolha uma opção: ", 2, 1)
                                                break
                                            except ValueError:

                                                print("Digite apenas números")
                                            

                                    if opcao == 1:

                                            novo_nome = input("Digite um novo nome: ").upper()
                                            if not novo_nome.replace(" ", "").isalpha():

                                                print("Digite apenas letras")
                                                continue

                                            if novo_nome in despesas:

                                                print("Já existe uma despesa com esse nome")
                                                continue
                                                    
                                            nome_antigo = despesas[nome]
                                            del despesas[nome]
                                            despesas[novo_nome] = nome_antigo
                                            print("Nome atualizado")
                                            break

                                    elif opcao == 2:
                                            
                                            try:
                                                novo_valor = float(input("Digite o novo valor: "))

                                                if novo_valor <= 0:
                                                    print("Digite um valor maior que zero")
                                                    continue
                                                despesas[nome] = novo_valor

                                                print("Valor atualizado")
                                                break
                                            except ValueError:

                                                print("Digite um valor válido")
                                                
                                            
                            case 4:
                                if not despesas:
                                    
                                    print("Nenhuma despesa cadastrada")
                                    continue
                                
                                while True:
                                    nome = input("Digite o nome da despesa: ").upper()

                                    if not nome.replace(" ", "").isalpha():
                                            
                                            print("Digite apenas letras")
                                            continue
                                    if nome not in despesas:
                                            
                                            print("Despesa não encontrada")
                                            continue
                                    del despesas[nome]

                                    print("Despesa excluída")
                                    break

                            
                            
                            case 5:
                                break










                case 2:
                    while True:
                        interfaces.caixa_8op_maior(
                                "Menu de gestão financeira",
                                "1- Despesas Fixas",
                                "2- Custos de Insumos",
                                "3- Custo Unitário Ideal",
                                "4- Preço de Venda",
                                "5- Custo Unitário Real",
                                "6- Receita, Custos e Lucro",
                                "7- Ponto de Equilíbrio",
                                "8- Voltar"
                        )

                        while True:
                                try:
                                    print()
                                    opcoes = utils.opcoes_de_escolha("Escolha uma opção: ", 8, 1)
                                    print()
                                    break
                                
                                except ValueError:
                                    
                                    print("Digite apenas números")

                        match opcoes:
                                
                                case 1:
                                    
                                        
                                    if not despesas:
                                            
                                        print("Não existem despesas cadastras")
                                        
                                    else:
                                                                                        
                                        total_despesas = sum(despesas.values())

                                        for nome, valor in despesas.items():
                                             print(f"{nome}: R$ {valor:.2f}")

                                        print(f"\nTotal das despesas: R${total_despesas:.2f}")


                                case 2:
                                  pass


                                case 3:
                                  pass


                                case 4:
                                  pass


                                case 5:
                                  pass


                                case 6:
                                  pass


                                case 7:
                                  pass