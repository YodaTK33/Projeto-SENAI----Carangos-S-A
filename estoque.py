
<<<<<<< HEAD
from datetime import datetime

estoque = []

producao_diaria = 28

custo_insumos_veiculo = 0


# ==========================================
# CADASTRAR INSUMOS
# ==========================================

def cadastrar_insumos():

    global estoque

    print("\n===== ENTRADA DE INSUMOS =====")

    while len(estoque) < 10:

        print("\n== Cadastro de insumo ==")

        codigo = input("Código: ").strip()
        nome = input("Nome: ").strip()
        data_fabricacao = input("Data de fabricação (DD/MM/AAAA): ").strip()
        fornecedor = input("Fornecedor: ").strip()
        quantidade = input("Quantidade em estoque: ").strip()
        valor_unitario = input("Valor de compra unitário: ").strip()
        consumo = input("Consumo por veículo: ").strip()

        # Validar campos obrigatórios
        if (codigo == "" or nome == "" or fornecedor == ""):

            print("Todos os campos são obrigatórios!")
            continue

        # Validar data
        try:

            data = datetime.strptime(
                data_fabricacao, "%d/%m/%Y"
            )

            if data.date() > datetime.now().date():

                print("Data de fabricação não pode ser futura!")
                continue

        except ValueError:

            print("Data inválida!")
            continue

        # Validar números
        try:

            quantidade = int(quantidade)

            valor_unitario = float(
                valor_unitario.replace(",", ".")
            )

            consumo = float(
                consumo.replace(",", ".")
            )

            if quantidade < 0:

                print("Quantidade não pode ser negativa!")
                continue

            if valor_unitario <= 0 or consumo <= 0:

                print("Valor e consumo devem ser maiores que zero!")
                continue

        except ValueError:

            print("Digite números válidos!")
            continue

        # Normalizar código e nome
        codigo_normalizado = " ".join(
            codigo.upper().split()
        )

        nome_normalizado = " ".join(
            nome.upper().split()
        )

        situacao = "novo"

        # Verificar duplicidade
        for produto in estoque:

            codigo_existente = " ".join(
                produto["codigo"].upper().split()
            )

            nome_existente = " ".join(
                produto["nome"].upper().split()
            )

            if codigo_normalizado == codigo_existente:

                print("Produto já cadastrado!")
                situacao = "recusado"
                break

            if nome_normalizado == nome_existente:

                print("Produto já cadastrado com outro código!")
                situacao = "recusado"
                break

        if situacao == "recusado":

            continue

        # Criar dicionário
        novo_produto = {

            "codigo": codigo,
            "nome": nome,
            "data_fabricacao": data_fabricacao,
            "fornecedor": fornecedor,
            "quantidade": quantidade,
            "valor_unitario": valor_unitario,
            "consumo_por_veiculo": consumo

        }

        estoque.append(novo_produto)

        print("Insumo cadastrado com sucesso!")

        print("Total cadastrado:", len(estoque))

    print("\nLimite mínimo de 10 insumos atingido!")


# ==========================================
# PESQUISAR INSUMOS
# ==========================================

def pesquisar_insumos():

    print("\n===== PESQUISAR INSUMOS =====")

    if len(estoque) == 0:

        print("Estoque vazio!")
        return

    pesquisa = input(
        "Digite o código ou nome do insumo: "
    ).strip().upper()

    encontrado = False

    for produto in estoque:

        codigo = produto["codigo"].upper()
        nome = produto["nome"].upper()

        if pesquisa == codigo or pesquisa in nome:

            print("\n--------------------------")
            print("Código:", produto["codigo"])
            print("Nome:", produto["nome"])
            print("Fornecedor:", produto["fornecedor"])
            print("Quantidade:", produto["quantidade"])
            print("Valor unitário: R$",
                  round(produto["valor_unitario"], 2))
            print("Consumo por veículo:",
                  produto["consumo_por_veiculo"])

            encontrado = True

    if not encontrado:

        print("Insumo não encontrado!")


# ==========================================
# CALCULAR ESTOQUE E CUSTOS
# ==========================================

def calcular_estoque():

    global custo_insumos_veiculo

    print("\n===== RELATÓRIO DE CUSTOS =====")

    if len(estoque) < 10:

        print("Cadastre pelo menos 10 insumos primeiro!")
        return

    total_estoque = 0
    total_diario = 0
    total_semanal = 0
    total_mensal = 0
    total_anual = 0

    custo_insumos_veiculo = 0

    for produto in estoque:

        quantidade = produto["quantidade"]
        valor_unitario = produto["valor_unitario"]
        consumo = produto["consumo_por_veiculo"]

        # Valor do estoque
        valor_total = quantidade * valor_unitario

        total_estoque += valor_total

        # Consumo diário
        consumo_diario = consumo * producao_diaria

        # Custo diário
        custo_diario = consumo_diario * valor_unitario

        # Outros custos
        custo_semanal = custo_diario * 6
        custo_mensal = custo_diario * 25
        custo_anual = custo_mensal * 12

        # Cobertura do estoque
        if consumo_diario > 0:

            cobertura = quantidade / consumo_diario

        else:

            cobertura = 0

        # Somar os custos
        total_diario += custo_diario
        total_semanal += custo_semanal
        total_mensal += custo_mensal
        total_anual += custo_anual

        # Custo por veículo
        custo_insumos_veiculo += (
            consumo * valor_unitario
        )

        print("\n--------------------------")
        print("Insumo:", produto["nome"])
        print("Valor em estoque: R$", round(valor_total, 2))
        print("Consumo diário:", round(consumo_diario, 2))
        print("Custo diário: R$", round(custo_diario, 2))
        print("Custo semanal: R$", round(custo_semanal, 2))
        print("Custo mensal: R$", round(custo_mensal, 2))
        print("Custo anual: R$", round(custo_anual, 2))
        print("Cobertura:", round(cobertura, 2), "dias")

        # Verificar reposição
        if cobertura < 6:

            print("ATENÇÃO: REPOR INSUMO!")

        else:

            print("Situação: OK")

    # Mostrar totais
    print("\n========== TOTAIS ==========")

    print("Valor total do estoque: R$",
          round(total_estoque, 2))

    print("Custo diário: R$",
          round(total_diario, 2))

    print("Custo semanal: R$",
          round(total_semanal, 2))

    print("Custo mensal: R$",
          round(total_mensal, 2))

    print("Custo anual: R$",
          round(total_anual, 2))

    print("\nCUSTO DE INSUMOS POR VEÍCULO: R$",
          round(custo_insumos_veiculo, 2))


# ==========================================
# GERAR RELATÓRIO TXT
# ==========================================

def gerar_relatorio():

    print("\n===== GERAR RELATÓRIO =====")

    if len(estoque) < 10:

        print("Cadastre pelo menos 10 insumos primeiro!")
        return

    total_estoque = 0
    total_diario = 0
    total_semanal = 0
    total_mensal = 0
    total_anual = 0
    custo_total_veiculo = 0

    with open(
        "relatorio_estoque.txt",
        "w",
        encoding="utf-8"
    ) as arquivo:

        arquivo.write("===== RELATORIO DE ESTOQUE =====\n")

        arquivo.write(
            f"Producao diaria: {producao_diaria} veiculos\n"
        )

        for produto in estoque:

            quantidade = produto["quantidade"]
            valor_unitario = produto["valor_unitario"]
            consumo = produto["consumo_por_veiculo"]

            valor_total = quantidade * valor_unitario

            consumo_diario = consumo * producao_diaria

            custo_diario = consumo_diario * valor_unitario
            custo_semanal = custo_diario * 6
            custo_mensal = custo_diario * 25
            custo_anual = custo_mensal * 12

            if consumo_diario > 0:

                cobertura = quantidade / consumo_diario

            else:

                cobertura = 0

            total_estoque += valor_total
            total_diario += custo_diario
            total_semanal += custo_semanal
            total_mensal += custo_mensal
            total_anual += custo_anual

            custo_total_veiculo += (
                consumo * valor_unitario
            )

            arquivo.write("\n--------------------------\n")
            arquivo.write(f"Código: {produto['codigo']}\n")
            arquivo.write(f"Nome: {produto['nome']}\n")
            arquivo.write(f"Fornecedor: {produto['fornecedor']}\n")
            arquivo.write(f"Quantidade: {quantidade}\n")
            arquivo.write(f"Valor unitário: R$ {valor_unitario:.2f}\n")
            arquivo.write(f"Valor em estoque: R$ {valor_total:.2f}\n")
            arquivo.write(f"Consumo por veículo: {consumo}\n")
            arquivo.write(f"Custo diário: R$ {custo_diario:.2f}\n")
            arquivo.write(f"Custo semanal: R$ {custo_semanal:.2f}\n")
            arquivo.write(f"Custo mensal: R$ {custo_mensal:.2f}\n")
            arquivo.write(f"Custo anual: R$ {custo_anual:.2f}\n")
            arquivo.write(f"Cobertura: {cobertura:.2f} dias\n")

            if cobertura < 6:

                arquivo.write("SITUACAO: REPOR INSUMO!\n")

            else:

                arquivo.write("SITUACAO: OK\n")

        arquivo.write("\n========== TOTAIS ==========\n")
        arquivo.write(f"Valor total do estoque: R$ {total_estoque:.2f}\n")
        arquivo.write(f"Custo diario: R$ {total_diario:.2f}\n")
        arquivo.write(f"Custo semanal: R$ {total_semanal:.2f}\n")
        arquivo.write(f"Custo mensal: R$ {total_mensal:.2f}\n")
        arquivo.write(f"Custo anual: R$ {total_anual:.2f}\n")
        arquivo.write(
            f"Custo por veiculo: R$ {custo_total_veiculo:.2f}\n"
        )

    print("Relatório gerado com sucesso!")


# ==========================================
# MENU DE ESTOQUE
# ==========================================

def menu_estoque():

    while True:

        print("\n========== MENU DE ESTOQUE ==========")
        print("1 - Cadastrar insumos")
        print("2 - Pesquisar insumos")
        print("3 - Calcular estoque e custos")
        print("4 - Gerar relatório")
        print("0 - Voltar")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":

            cadastrar_insumos()

        elif opcao == "2":

            pesquisar_insumos()

        elif opcao == "3":

            calcular_estoque()

        elif opcao == "4":

            gerar_relatorio()

        elif opcao == "0":

            print("Voltando ao menu principal...")

            return custo_insumos_veiculo

        else:

            print("Opção inválida!")
=======

def estoque():

    while True:

        print("====================================")
        print("=========ESTOQUE DE INSUMOS=========")
        print("====================================")
        
        break
>>>>>>> d011f26c6d20b1db4ae9e0feda308199caf9ab3e
