def financeiro():
    """Módulo de gestão financeira do Projeto SENAI----Carangos-S-A

    Este módulo permite cadastrar, consultar, alterar e excluir despesas fixas
    Também apresenta o menu onde serão implementados os cálculos financeiros
    que utilizam informações de outros módulos do sistema

    Integrações previstas no projeto:
    - Módulo 2: fornece os custos dos insumos
    - Módulo 1: fornece a produção real de veículos
    - Este módulo: mantém as despesas fixas e realiza os cálculos financeiros
    """

    import math
    import json
    import interfaces
    import utils
    import config

    # Dicionário que guarda as despesas fixas cadastradas durante a execução
    # Chave: nome da despesa. Valor: custo correspondente em reais
    # Exemplo: {"ÁGUA": 150.0, "ENERGIA": 300.0}
        # Tenta recuperar as despesas cadastradas anteriormente
    try:

        with open("despesas.json", "r", encoding="utf-8") as arquivo:

            despesas = json.load(arquivo)

    # Caso o arquivo ainda não exista, utiliza as despesas iniciais
    except FileNotFoundError:

        despesas = {
            "ÁGUA": 1500.00,
            "LUZ": 800.00,
            "SALÁRIOS": 8000.00,
            "IMPOSTOS": 1200.00
        }

        # Cria o arquivo com as despesas iniciais
        with open("despesas.json", "w", encoding="utf-8") as arquivo:

            json.dump(despesas, arquivo, indent=4, ensure_ascii=False)

    # Laço principal: mantém o módulo aberto até o usuário sair pelos menus
    while True:
        
        interfaces.caixa_2op(
            "O que você deseja?",
            "1- Cadastrar despesas",
            "2- Menu de Gestão Financeira"
        )

        # Lê uma opção entre 1 e 2. A função utilitária também valida a entrada
        try:
            opcao = utils.opcoes_de_escolha("Escolha uma opção: ", 2, 1)
        except ValueError:
          
            print("Digite apenas números")

        else:
            # match/case direciona o programa conforme a opção escolhida
            match opcao:

                case 1:

                    # Solicita o nome da despesa
                    while True:

                        despesa = input("Digite o nome da despesa: ").strip().upper()

                        # Verifica se o nome contém apenas letras e espaços
                        if not despesa.replace(" ", "").isalpha():
                            print("Digite apenas letras")
                            continue

                        # Verifica se a despesa já está cadastrada
                        if despesa in despesas:
                            print("Essa despesa já existe")
                            continue

                        break

                    # Solicita o valor da despesa
                    while True:

                        try:
                            valor = float(input("Digite o valor da despesa: R$ "))

                            # Impede o cadastro de valores negativos
                            if valor < 0:
                                print("Digite um valor maior ou igual a zero")
                                continue

                            break

                        except ValueError:
                            print("Digite apenas números válidos")

                    # Armazena o nome e o valor da despesa
                    despesas[despesa] = valor

                    # Salva todas as despesas no arquivo JSON.
                    with open("despesas.json", "w", encoding="utf-8") as arquivo:

                        json.dump(despesas, arquivo, indent=4, ensure_ascii=False)

                    # Confirma o cadastro da despesa.
                    print("Despesa cadastrada com sucesso!")
                    print(f"Nome: {despesa}")
                    print(f"Valor: R$ {valor:.2f}")
                case 2:
                    # Abre o menu que reúne as consultas e os cálculos financeiros do projeto
                    while True:
                        interfaces.caixa_10op_maior(
                            "Menu de Gestão Financeira",
                            "1- Despesas Fixas",
                            "2- Custo de Insumos",
                            "3- Custo Unitário Ideal",
                            "4- Preço de Venda",
                            "5- Custo Unitário Real",
                            "6- Receita, Custos e Lucro",
                            "7- Ponto de Equilíbrio",
                            "8- Gerar Relatório TXT",
                            "9- Gerar Relatório JSON",
                            "10- Voltar"
                        )


                        while True:
                            try:
                                opcoes = utils.opcoes_de_escolha("Escolha uma opção: ", 10, 1)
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

                                # Tenta obter o custo de insumos por veículo
                                # diretamente do módulo de Estoque
                                try:

                                    # Abre o arquivo estoque.json no modo de leitura ("r")
                                    # O encoding permite a leitura de caracteres acentuados
                                    # O with open fecha o arquivo automaticamente após a leitura
                                    with open("estoque.json", "r", encoding="utf-8") as arquivo:

                                        # Converte o conteúdo do arquivo JSON em um
                                        # dicionário Python e armazena na variável dados
                                        dados = json.load(arquivo)

                                    # Acessa o dicionário "totais" e obtém o valor
                                    # armazenado na chave "custo_insumos_veiculo"
                                    # Esse valor representa o custo de insumos por veículo
                                    custo_insumos = dados["totais"]["custo_insumos_veiculo"]

                                # Trata os possíveis erros durante a obtenção dos dados:
                                # FileNotFoundError: o arquivo não foi encontrado
                                # KeyError: a chave procurada não existe no dicionário
                                # JSONDecodeError: o arquivo JSON está vazio ou inválido
                                except (FileNotFoundError, KeyError, json.JSONDecodeError):

                                    
                                    
                                    print("Custo de insumos não encontrado no módulo de Estoque.")

                                    # Solicita o valor manualmente ao usuário.
                                    # Utiliza a função de validação do módulo utils.py
                                    # para aceitar somente números maiores ou iguais a zero
                                    custo_insumos = utils.obter_float_positivo(
                                        "Digite o custo de insumos por veículo: R$ "
                                    )

                                
                                
                                
                                print(f"Custo de insumos por veículo: R$ {custo_insumos:.2f}")

                            case 3:

                                # Calcula o total das despesas fixas mensais
                                # somando todos os valores do dicionário despesas
                                total_despesas = sum(despesas.values())

                                # Obtém a capacidade ideal mensal
                                # A capacidade ideal da empresa é de 700 veículos por mês
                                capacidade_ideal = config.CAPACIDADE_TOTAL_MENSAL

                                # Divide o total das despesas fixas pela capacidade ideal
                                # Dessa forma, descobrimos o custo fixo por veículo
                                custo_fixo_unitario = total_despesas / capacidade_ideal

                                # Soma o custo fixo por veículo ao custo de insumos
                                
                                custo_unitario_ideal = custo_fixo_unitario + custo_insumos

                                # Exibe as informações utilizadas no cálculo
                                print(f"Despesas fixas: R$ {total_despesas:.2f}")
                                print(f"Capacidade ideal: {capacidade_ideal} veículos")
                                print(f"Custo de insumos: R$ {custo_insumos:.2f}")
                                print(f"Custo fixo por veículo: R$ {custo_fixo_unitario:.2f}")

                                
                                print(f"\nCusto unitário ideal: R$ {custo_unitario_ideal:.2f}")

                            case 4:

                                # Obtém o percentual de lucro definido
                                # O valor 0.50 representa 50%.
                                percentual_lucro = config.PERCENTUAL_LUCRO

                                # Calcula o valor do lucro desejado por veículo,
                                # multiplicando o custo unitário ideal pelo percentual de lucro.
                                lucro_unitario = custo_unitario_ideal * percentual_lucro

                                # Calcula o preço de venda somando o custo unitário ideal,
                                # ao valor do lucro desejado.
                                preco_venda = custo_unitario_ideal + lucro_unitario

                                
                                print(f"Custo unitário ideal: R$ {custo_unitario_ideal:.2f}")

                                
                                print(f"Percentual de lucro: {percentual_lucro * 100:.0f}%")

                                
                                print(f"Lucro desejado por veículo: R$ {lucro_unitario:.2f}")

                                
                                print(f"\nPreço de venda: R$ {preco_venda:.2f}")

                            case 5:

                                # Calcula o total das despesas fixas mensais
                                total_despesas = sum(despesas.values())

                                # Tenta obter a produção mensal do módulo Operacional
                                try:

                                    # Abre o arquivo JSON no modo de leitura
                                    with open("relatorio_operacional.json", "r", encoding="utf-8") as arquivo:

                                        # Converte o conteúdo do JSON em um dicionário
                                        dados = json.load(arquivo)

                                    # Obtém a string que contém o resumo operacional
                                    resumo = dados["Resumo"]

                                    # Separa o texto a partir de "Projeção mensal:"
                                    producao_real = resumo.split("Projeção mensal:")[1]

                                    # Remove as informações que aparecem depois
                                    # do valor da projeção mensal
                                    producao_real = producao_real.split("Eficiência:")[0]

                                    # Remove os espaços e converte o texto em um número
                                    # O round arredonda a projeção para um número inteiro
                                    producao_real = round(float(producao_real.strip()))

                                    # Impede que uma produção negativa seja utilizada
                                    if producao_real < 0:
                                        raise ValueError

                                # Caso não seja possível obter a produção pelo JSON,
                                # solicita o valor manualmente ao usuário
                                except (FileNotFoundError, KeyError, json.JSONDecodeError,
                                        IndexError, ValueError, TypeError):

                                    print("Produção mensal não encontrada no módulo Operacional.")

                                    producao_real = utils.obter_inteiro_positivo_ou_zero(
                                        "Digite a produção mensal real: "
                                    )

                                # Verifica se a produção é zero para evitar divisão por zero
                                if producao_real == 0:

                                    custo_unitario_real = None

                                    print("Não é possível calcular o custo unitário real.")
                                    print("Nenhum veículo foi produzido no mês.")

                                else:

                                    # Calcula o custo fixo por veículo
                                    custo_fixo_real = total_despesas / producao_real

                                    # Soma o custo fixo ao custo de insumos
                                    custo_unitario_real = custo_fixo_real + custo_insumos

                                    # Exibe os dados utilizados no cálculo
                                    print(f"Despesas fixas: R$ {total_despesas:.2f}")
                                    print(f"Produção mensal: {producao_real} veículos")
                                    print(f"Custo de insumos: R$ {custo_insumos:.2f}")
                                    print(f"Custo fixo real: R$ {custo_fixo_real:.2f}")

                                    
                                    print(f"\nCusto unitário real: R$ {custo_unitario_real:.2f}")

                            case 6:

                                # Calcula o total das despesas fixas mensais,
                                # somando todos os valores
                                total_despesas = sum(despesas.values())

                                # Calcula a receita total da empresa, multiplicando
                                # o preço de venda do case 4 pela produção real do case 5
                                receita_total = preco_venda * producao_real

                                # Calcula o custo variável total, multiplicando o custo
                                # de insumos pela quantidade de veículos lavados
                                custo_variavel_total = custo_insumos * producao_real

                                # Calcula o custo total da empresa, somando as despesas
                                # fixas mensais aos custos variáveis
                                custo_total = total_despesas + custo_variavel_total

                                # Calcula o lucro da empresa, subtraindo o custo total
                                # da receita total
                                lucro = receita_total - custo_total

                                # Exibe as informações utilizadas nos cálculos
                                print(f"Produção mensal: {producao_real} veículos")
                                print(f"Preço de venda: R$ {preco_venda:.2f}")
                                print(f"Despesas fixas: R$ {total_despesas:.2f}")
                                print(f"Custo variável total: R$ {custo_variavel_total:.2f}")

                                # Exibe os resultados financeiros da empresa.
                                print(f"\nReceita total: R$ {receita_total:.2f}")
                                print(f"Custo total: R$ {custo_total:.2f}")
                                print(f"Resultado financeiro: R$ {lucro:.2f}")

                                # Verifica se a empresa obteve lucro.
                                if lucro > 0:

                                    print("Situação financeira: LUCRO")

                                # Verifica se a empresa teve prejuízo.
                                elif lucro < 0:

                                    print("Situação financeira: PREJUÍZO")

                                # Caso o resultado seja zero, significa que a receita
                                # foi suficiente apenas para cobrir todos os custos.
                                else:

                                    print("Situação financeira: EQUILÍBRIO")

                            case 7:

                                # Calcula o total das despesas fixas mensais,
                                # somando todos os valores do dicionário despesas
                                total_despesas = sum(despesas.values())

                                # Calcula a margem de contribuição por veículo,
                                # subtraindo o custo de insumos do preço de venda.
                                # Esse valor representa quanto cada lavagem contribui
                                # para pagar as despesas fixas da empresa
                                margem_contribuicao = preco_venda - custo_insumos

                                # Verifica se a margem de contribuição é maior que zero.
                                # Isso evita uma divisão por zero ou um resultado negativo
                                if margem_contribuicao <= 0:

                                    
                                    ponto_equilibrio = None

                                    print("Não é possível calcular o ponto de equilíbrio.")
                                    print("O preço de venda deve ser maior que o custo de insumos.")

                                else:

                                    # Divide o total das despesas fixas pela
                                    # margem de contribuição por veículo
                                    # O math.ceil() arredonda o resultado para cima,
                                    # pois não é possível lavar uma fração de um veículo.
                                    ponto_equilibrio = math.ceil(
                                        total_despesas / margem_contribuicao
                                    )

                                    
                                    print(f"Despesas fixas: R$ {total_despesas:.2f}")
                                    print(f"Preço de venda: R$ {preco_venda:.2f}")
                                    print(f"Custo de insumos: R$ {custo_insumos:.2f}")
                                    print(f"Margem de contribuição: R$ {margem_contribuicao:.2f}")

                                    
                                    
                                    print(f"\nPonto de equilíbrio: {ponto_equilibrio} veículos")

                            case 8:

                                # Abre o arquivo no modo de escrita.
                                # Caso não exista, será criado automaticamente.
                                with open("relatorio_financeiro.txt", "w", encoding="utf-8") as arquivo:

                                    
                                    arquivo.write("RELATÓRIO FINANCEIRO - CARANGOS S/A\n\n")

                                    # Percorre as despesas cadastradas
                                    for nome, valor in despesas.items():
                                        arquivo.write(f"{nome}: R$ {valor:.2f}\n")

                                    # Escreve o total das despesas fixas
                                    arquivo.write(f"\nTotal de despesas: R$ {sum(despesas.values()):.2f}\n")


                            case 9:

                                # Cria um dicionário com os dados do relatório.
                                relatorio = {
                                    "empresa": "Carangos S/A",
                                    "modulo": "Financeiro",
                                    "despesas": despesas,
                                    "total_despesas": sum(despesas.values())
                                }

                                # Abre ou cria o arquivo JSON no modo de escrita.
                                with open("relatorio_financeiro.json", "w", encoding="utf-8") as arquivo:

                                    # Converte o dicionário para o formato JSON.
                                    # indent=4 organiza visualmente as informações.
                                    # ensure_ascii=False preserva os acentos.
                                    json.dump(relatorio, arquivo, indent=4, ensure_ascii=False)

                                

                                