
from datetime import datetime
import json
import os


def cadastrar_estoque():

    producao_diaria = 28
    estoque = []

    # ==========================================
    # CARREGAR BANCO DE DADOS ANTERIOR
    # ==========================================

    if os.path.exists("estoque.json"):

        try:

            with open("estoque.json", "r", encoding="utf-8") as arquivo:

                banco_dados = json.load(arquivo)

                estoque = banco_dados.get(
                    "insumos",
                    banco_dados.get("estoque", [])
                )

            print("\nBanco de dados carregado!")
            print("Insumos já cadastrados:", len(estoque))

        except (json.JSONDecodeError, TypeError):

            print("ERRO: Não foi possível ler o banco de dados.")
            print("O cadastro foi cancelado para proteger os dados antigos.")
            return 0

    else:

        print("\nNovo banco de dados criado!")

    # ==========================================
    # CADASTRAR 10 NOVOS INSUMOS
    # ==========================================

    cadastrados = 0

    print("\n========== CADASTRO DE INSUMOS ==========")
    print("Cadastre 10 novos insumos.\n")

    while cadastrados < 10:

        print(f"\n===== NOVO INSUMO {cadastrados + 1}/10 =====")

        codigo = input("Código: ").strip()
        nome = input("Nome: ").strip()
        data_fabricacao = input("Data de fabricação (DD/MM/AAAA): ").strip()
        fornecedor = input("Fornecedor: ").strip()
        quantidade = input("Quantidade em estoque: ").strip()
        valor_unitario = input("Valor unitário: ").strip()
        consumo = input("Consumo por veículo: ").strip()

        # Validar campos obrigatórios

        if not all([
            codigo,
            nome,
            data_fabricacao,
            fornecedor,
            quantidade,
            valor_unitario,
            consumo
        ]):

            print("Todos os campos são obrigatórios!")
            continue

        # Validar data

        try:

            data = datetime.strptime(
                data_fabricacao, "%d/%m/%Y"
            )

            if data.date() > datetime.now().date():

                print("A data não pode ser futura!")
                continue

        except ValueError:

            print("Data inválida! Use DD/MM/AAAA.")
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

                print("A quantidade não pode ser negativa!")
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

        duplicado = False

        # Verificar duplicidade em todo o banco

        for produto in estoque:

            codigo_existente = " ".join(
                produto["codigo"].upper().split()
            )

            nome_existente = " ".join(
                produto["nome"].upper().split()
            )

            if codigo_normalizado == codigo_existente:

                print("Esse código já existe no banco de dados!")
                duplicado = True
                break

            if nome_normalizado == nome_existente:

                print("Esse nome já existe no banco de dados!")
                duplicado = True
                break

        if duplicado:

            continue

        # Criar insumo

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

        cadastrados += 1

        print("\nInsumo cadastrado com sucesso!")
        print("Novos cadastrados:", cadastrados, "/ 10")
        print("Total no banco:", len(estoque))

    # ==========================================
    # CALCULAR CUSTOS DE TODOS OS INSUMOS
    # ==========================================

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

        # Valor total do estoque

        valor_total = quantidade * valor_unitario

        # Consumo diário

        consumo_diario = consumo * producao_diaria

        # Custos por período

        custo_diario = consumo_diario * valor_unitario
        custo_semanal = custo_diario * 6
        custo_mensal = custo_diario * 25
        custo_anual = custo_mensal * 12

        # Cobertura

        cobertura = quantidade / consumo_diario

        # Custo por veículo

        custo_por_veiculo = consumo * valor_unitario

        # Somar valores

        total_estoque += valor_total
        total_diario += custo_diario
        total_semanal += custo_semanal
        total_mensal += custo_mensal
        total_anual += custo_anual

        custo_insumos_veiculo += custo_por_veiculo

        # Guardar cálculos no insumo

        produto["valor_total_estoque"] = round(valor_total, 2)
        produto["consumo_diario"] = round(consumo_diario, 2)
        produto["custo_diario"] = round(custo_diario, 2)
        produto["custo_semanal"] = round(custo_semanal, 2)
        produto["custo_mensal"] = round(custo_mensal, 2)
        produto["custo_anual"] = round(custo_anual, 2)
        produto["cobertura_dias"] = round(cobertura, 2)
        produto["custo_por_veiculo"] = round(custo_por_veiculo, 2)

        if cobertura < 6:

            produto["situacao"] = "REPOR"

        else:

            produto["situacao"] = "OK"

    # ==========================================
    # ORGANIZAR TOTAIS
    # ==========================================

    totais = {

        "valor_total_estoque": round(total_estoque, 2),
        "custo_diario": round(total_diario, 2),
        "custo_semanal": round(total_semanal, 2),
        "custo_mensal": round(total_mensal, 2),
        "custo_anual": round(total_anual, 2),
        "custo_insumos_veiculo": round(custo_insumos_veiculo, 2)

    }

    # ==========================================
    # GERAR ARQUIVO TXT
    # ==========================================

    cabecalho = [
        "Insumo",
        "Qtd",
        "Valor unit.",
        "Consumo/veiculo",
        "Consumo/dia",
        "Custo dia",
        "Semana",
        "Mes",
        "Ano",
        "Cobertura"
    ]

    linhas = []

    for produto in estoque:

        # Formatar valores em reais

        valor_formatado = (
            f"{produto['valor_unitario']:,.2f}"
            .replace(",", "@").replace(".", ",").replace("@", ".")
        )

        custo_dia_formatado = (
            f"{produto['custo_diario']:,.2f}"
            .replace(",", "@").replace(".", ",").replace("@", ".")
        )

        semana_formatada = (
            f"{produto['custo_semanal']:,.2f}"
            .replace(",", "@").replace(".", ",").replace("@", ".")
        )

        mes_formatado = (
            f"{produto['custo_mensal']:,.2f}"
            .replace(",", "@").replace(".", ",").replace("@", ".")
        )

        ano_formatado = (
            f"{produto['custo_anual']:,.2f}"
            .replace(",", "@").replace(".", ",").replace("@", ".")
        )

        quantidade_formatada = (
            f"{produto['quantidade']:,}".replace(",", ".")
        )

        linha = [

            produto["nome"],
            quantidade_formatada,
            "R$ " + valor_formatado,
            f"{produto['consumo_por_veiculo']:g}",
            f"{produto['consumo_diario']:g}",
            "R$ " + custo_dia_formatado,
            "R$ " + semana_formatada,
            "R$ " + mes_formatado,
            "R$ " + ano_formatado,
            f"{produto['cobertura_dias']:.2f} dias - {produto['situacao']}"

        ]

        linhas.append(linha)

    # Calcular largura automática das colunas

    larguras = []

    for i in range(len(cabecalho)):

        maior = len(cabecalho[i])

        for linha in linhas:

            if len(str(linha[i])) > maior:
                maior = len(str(linha[i]))

        larguras.append(maior + 2)

    separador = "-+-".join(
        "-" * largura for largura in larguras
    )

    with open("estoque.txt", "w", encoding="utf-8") as arquivo:

        arquivo.write("========== RELATORIO DE ESTOQUE ==========\n")
        arquivo.write(f"Producao ideal: {producao_diaria} veiculos/dia\n")
        arquivo.write(f"Total de insumos cadastrados: {len(estoque)}\n\n")

        # Cabeçalho

        arquivo.write(
            " | ".join(
                cabecalho[i].ljust(larguras[i])
                for i in range(len(cabecalho))
            ) + "\n"
        )

        arquivo.write(separador + "\n")

        # Todas as linhas de insumos

        for linha in linhas:

            arquivo.write(
                " | ".join(
                    str(linha[i]).ljust(larguras[i])
                    for i in range(len(linha))
                ) + "\n"
            )

        # Totais

        arquivo.write("\n" + separador + "\n")
        arquivo.write("\n========== TOTAIS ==========\n")

        arquivo.write(f"Valor total do estoque: R$ {total_estoque:.2f}\n")
        arquivo.write(f"Custo diario: R$ {total_diario:.2f}\n")
        arquivo.write(f"Custo semanal: R$ {total_semanal:.2f}\n")
        arquivo.write(f"Custo mensal: R$ {total_mensal:.2f}\n")
        arquivo.write(f"Custo anual: R$ {total_anual:.2f}\n")

        arquivo.write(
            f"Custo de insumos por veiculo: R$ {custo_insumos_veiculo:.2f}\n"
        )

    # ==========================================
    # GERAR ARQUIVO JSON
    # ==========================================

    banco_dados = {

        "producao_diaria": producao_diaria,
        "quantidade_insumos": len(estoque),
        "insumos": estoque,
        "totais": totais

    }

    with open("estoque.json", "w", encoding="utf-8") as arquivo:

        json.dump(
            banco_dados,
            arquivo,
            indent=4,
            ensure_ascii=False
        )

    # ==========================================
    # FINALIZAÇÃO
    # ==========================================

    print("\n========== CADASTRO FINALIZADO ==========")

    print("Novos insumos cadastrados:", cadastrados)
    print("Total de insumos no banco:", len(estoque))

    print("\nCusto de insumos por veículo: R$",
          round(custo_insumos_veiculo, 2))

    print("\nArquivos atualizados:")
    print("- estoque.txt")
    print("- estoque.json")

    return custo_insumos_veiculo


# CHAMADA DA FUNÇÃO

custo_insumos_veiculo = cadastrar_estoque()
