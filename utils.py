
import time

#===============================================Funções gerais===============================================

def obter_float(mensagem):

    while True:

        try:

            a = float(input(mensagem))
            return a

        except ValueError:

            print()
            print("Digite apenas números inteiros!")
            print()


def obter_float_positivo(mensagem):

    while True:

        try:

            a = float(input(mensagem))

            if a >= 0:

                return a
            
            else:
                
                print()
                print("Digite um valor válido!")
                print()
            
        except ValueError:

            print()
            print("Digite apenas números inteiros!")
            print()


def obter_inteiro(mensagem):

    while True:

        try:

            a = int(input(mensagem))
            return a
            
        except ValueError:
            print()
            print("Digite apenas números inteiros!")
            print()


def obter_inteiro_positivo(mensagem):

    while True:

        try:

            a = int(input(mensagem))

            if a > 0:

                return a
            
            else:

                print()
                print("Digite um valor positivo!")
                print()

        except ValueError:
            print()
            print("Digite apenas números inteiros!")
            print()


def obter_inteiro_positivo_ou_zero(mensagem):

    while True:

        try:

            a = int(input(mensagem))

            if a >= 0:

                return a
            
            else:

                print()
                print("Digite um valor positivo!")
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

def obter_sim_ou_nao(mensagem):

    while True:

        a = str(input(mensagem))

        if a in ["Não", "N", "Nã", "No", "Nao", "nao", "n", "não", "nã", "no", "na", "NAO", "NÃO", "NÃo"]:
            return False

        elif a in ["Sim", "s", "S", "Si", "Yes", "yes", "ye", "yea", "y", "y", "sim", "si", "SIM", "SiM", "sIm"]:
            return True

        else:
            print()
            print("Digite sim ou não!")
            print()


def obter_nome(mensagem):

    while True:

        a = str(input(mensagem))

        if a.replace(" ", "") == "0":
            return "0"

        if a != "" and a.replace(" ", "").isalpha():
            return a

        else:
            print()
            print("Digite um nome válido!")
            print()

def obter_senha(mensagem):

    while True:

        a = input(mensagem)

        if not a.isdigit():
            print()
            print("Digite apenas números!")
            print()
            continue

        if len(a) != 4:

            print()
            print("Digite uma senha de 4 digitos!")
            print()

        else:

            print()
            print("Senha registrada com sucesso!")
            print()

            return a



def obter_senha2(mensagem):

    while True:

        a = input(mensagem)

        if a.replace(" ", "") == "sair":
            return "sair"

        if not a.isdigit():
            print()
            print("Digite apenas números!")
            print()
            continue

        if len(a) != 4:

            print()
            print("Digite uma senha de 4 digitos!")
            print()

        else:

            print()
            print("Senha registrada com sucesso!")
            print()

            return a


def obter_cpf(mensagem):

    while True:

        cpf = str(input(mensagem))

        if len(cpf.replace(".", "").replace("-", "")) == 11:

            cpf = cpf.replace(".", "").replace("-", "")

            cpf = f"{cpf[0:3]}.{cpf[3:6]}.{cpf[6:9]}-{cpf[9:11]}"

            return cpf

        elif len(cpf.replace(".", "").replace("-", "")) < 11:

            print()
            print("Cpf inválido! Muito pequeno.")
            print()

        elif len(cpf.replace(".", "").replace("-", "")) > 11:

            print()
            print("Cpf inválido! Muito longo.")
            print()

        elif cpf.isalpha():

            print()
            print("Cpf inválido!")
            print()

def registrar_funcionario_rh():

    while True:

        print()
        print("Digite 0 para voltar")
        print()

        nome = obter_nome("Nome: ")

        if nome.replace(" ", "") == "0":

            nome, cpf = "0", "000000000"

            return nome, cpf 
        
        nome_cadastrado = False

        try:

            with open("funcionarios_rh.txt", "r", encoding="utf-8") as arquivo:

                for linha in arquivo:

                    nome_registrado, cpf_registrado = linha.strip().split(":")

                    if nome.lower().replace(" ", "") == nome_registrado.lower().replace(" ", ""):

                        nome_cadastrado = True

        except FileNotFoundError:
            pass

        try:
        
            with open("funcionarios_temporarios.txt", "r", encoding="utf-8") as arquivo:
        
                for linha in arquivo:
        
                    nome_registrado, cpf_registrado = linha.strip().split(":")
        
                    if nome.lower().replace(" ", "") == nome_registrado.lower().replace(" ", ""):
                                
                        nome_cadastrado = True
        
        except FileNotFoundError:
            pass

        if nome_cadastrado == True:
            print()
            print("Funcionário já cadastrado!")
            print()
            time.sleep(2.5)

        else:
            break

    while True:
                            
        cpf = obter_cpf("Cpf: ")

        cpf_json = cpf.replace(".", "").replace("-", "")

        cpf_cadastrado = False

        try:

            with open("funcionarios_rh.txt", "r", encoding="utf-8") as arquivo:

                for linha in arquivo:

                    nome_registrado, cpf_registrado = linha.strip().split(":")

                    if cpf_json == cpf_registrado:

                        cpf_cadastrado = True

        except FileNotFoundError:
            pass

        try:

            with open("funcionarios_temporarios.txt", "r", encoding="utf-8") as arquivo:

                for linha in arquivo:

                    nome_registrado, cpf_registrado = linha.strip().split(":")

                    if cpf_json == cpf_registrado:

                        cpf_cadastrado = True

        except FileNotFoundError:
            pass

        if cpf_cadastrado == True:
            print()
            print("Cpf já cadastrado!")
            print()
            time.sleep(2.5)

        else:
            break

    with open("funcionarios_temporarios.txt", "a", encoding="utf-8") as arquivo:

        arquivo.write(f"{nome}:{cpf_json}\n")

    return nome, cpf

def registrar_relatorio_rh_json():

    nome_e_cpf = {}

    with open("funcionarios_temporarios.txt", "r", encoding="utf-8") as arquivo:

        for linha in arquivo:

            nome_registrado, cpf_registrado = linha.strip().split(":")

            nome_e_cpf[nome_registrado] = cpf_registrado
        

    with open("funcionarios_rh.txt", "a", encoding="utf-8") as arquivo:

        for nome in nome_e_cpf:

            arquivo.write(f"{nome}:{nome_e_cpf[nome]}\n")

def obter_endereco(mensagem):

    while True:

        a = str(input(mensagem))

        if 4 <=  len(a) <= 24:
            return a

        if len(list(a)) > 24:
            print()
            print("Nome de endereço muito longo!")
            print()


        
        else:
            print()
            print("Digite um endereço válido!")
            print()

def obter_DDD(mensagem):

    while True:

        try:

            print()
            print("Ex: 71  --> (71)")
            print()
            a = int(input(mensagem))

            if len(str(a)) == 2:
                return a

            elif len(str(a)) > 2:
                print()
                print("DDD muito grande!")
                print()
                time.sleep(1)
            else:
                print()
                print("DDD muito curto!")
                print()
                time.sleep(1)

        except ValueError:
            print()
            print("Digite apenas números!")
            print()
            time.sleep(1)


def obter_telefone(mensagem):

    while True:

        try:

            print()
            print("Ex: 999999999 --> 99999-9999")
            print()
            
            a = int(input(mensagem))

            if str(a) == "0":
                return "0"

            if len(str(a)) == 9:
                return a

            elif len(str(a)) > 9:

                print()
                print("Telefone muito longo!")
                print()

            elif len(str(a)) < 9:
                print()
                print("Telefone muito curto!")
                print()

        except ValueError:

            print()
            print("Digite apenas número inteiros!")
            print()




#=============================================================================================================



#===================================Funções específicas===================================

def obter_producao_manha_e_tarde(mensagem):

    import config

    while True:

        try:

            a = int(input(mensagem))

            if a > 0:

                if a <= config.CAPACIDADE_DIARIA_PADRAO:
                    return a

                else:
                    print()
                    pergunta = obter_sim_ou_nao("Produção maior que a capacidade máxima. Confirmar o valor? ")
                    print()

                    if pergunta == True:
                        return a

            else:

                print()
                print("Digite um valor positivo!")
                print()

        except ValueError:
            print()
            print("Digite apenas números inteiros!")
            print()

def obter_producao_noite(mensagem):

    import config

    while True:

        try:

            a = int(input(mensagem))

            if a > 0:

                if a <= config.CAPACIDADE_DIARIA_NOITE:
                    return a

                else:
                    print()
                    pergunta = obter_sim_ou_nao("Produção maior que a capacidade máxima. Confirmar o valor? ")
                    print()

                    if pergunta == True:
                        return a

            else:

                print()
                print("Digite um valor positivo!")
                print()

        except ValueError:
            print()
            print("Digite apenas números inteiros!")
            print()

def obter_data():

    while True:

        try:
            while True:
                dia = int(input("Dia: "))

                if dia > 31 or dia < 1:
                            print()
                            print("Digite uma data válida")
                            print()

                else:
                    break

        except ValueError:
            print()
            print("Digite uma data válida!")
            print()
            continue

        break

    while True:

        try:
            while True:
                mes = int(input("Mês: "))

                if mes > 12 or mes < 1:
                    print()
                    print("Digite uma data válida!")
                    print()

                else:
                    break

        except ValueError:
            print()
            print("Digite uma data válida!")
            print()
            continue

        break

    while True:

        try:
            while True:
                ano = int(input("Ano: "))

                if ano < 2025 or ano > 2027:
                    print()
                    print("Digite uma data válida!")
                    print()

                else:
                    break

        except ValueError:
            print()
            print("Digite uma data válida!")
            print()
            continue

        data = f"{dia}/{mes}/{ano}"

        return data

def obter_hora():

    while True:
        try:

            print()
            print("-"*80)
            print("Ex: 201017  -->  20:10:17")
            print()

            a = input("Horário:")

            horas = a[:2]
            min = a[2:4]
            seg = a[4:]

            if len(a) != 6:
                print()
                print("Digite um horário válido!")
                print()
                continue

            if not a.isdigit():
                print()
                print("Digite um horário válido!")
                print()
                continue
            
            if 0 < int(horas) > 24:
                print()
                print("Digite um horário válido!")
                print()
                continue

            if 0 < int(min) > 60:
                print()
                print("Digite um horário válido!")
                print()
                continue

            if 0 < int(seg) > 60:
                print()
                print("Digite um horário válido!")
                print()
                continue

            horario = f"{a[:2]}:{a[2:4]}:{a[4:]}:"

            return horario

        except ValueError:
            print()
            print("Digite um horário válido!")
            print()


def obter_horas_trabalhadas(mensagem):

    while True:

        print("Max: 300")
        a = int(input(mensagem))

        if 0 <= a <= 300:
            return a

        else:
            print()
            print("Digite um valor válido!")
            print()


def eficiencia_string(eficiencia):

    if eficiencia >= 160:
        eficiencia = "Acima da meta"
        return eficiencia

    if 160 > eficiencia >= 95:
        eficiencia = "Excelente"
        return eficiencia

    if 95 > eficiencia >= 85:
        eficiencia = "Adequada"
        return eficiencia

    else:
        eficiencia = "Abaixo da meta"
        return eficiencia
#=========================================================================================


def registro_ou_login():

    senha_do_administrador = "9999"

    #Nome do usuário
    while True:
        print('Digite "sair"')
        usuario = obter_nome("Usuário: ")

        #Não pode ser admin
        if usuario.replace(" ", "").lower() == "admin":
            print()
            print("Digite um nome válido!")
            print()

        elif usuario.replace(" ", "").lower() == "sair":
            return "sair"

        else:
            break

    #Dizemos inicialmente que ele não está registrado
    registrado = False

    #Identificando situação de registrado ou não

    try:

        #Abrindo o arquivo para ler
        with open("login.txt", "r", encoding="utf-8") as arquivo:

            #Comparando cada item com o usuário
            for linha in arquivo:

                if linha.strip():

                    #Atribuindo variáveis aos dados 
                    permissao_registrada, usuario_registrado, senha_registrada = linha.strip().split(":")

                   
                    if usuario.lower().replace(" ", "") == usuario_registrado.lower().replace(" ", ""):

                        #Salvando umas variáveis
                        senha_correta = senha_registrada
                        permissao_do_usuario = permissao_registrada

                        #Se tiver algum igual, defina registrado como True
                        registrado = True

    #Se não tiver arquivo para ler. Registrado = False
    except FileNotFoundError:

        #Salvando os primeiros administradores
        with open("login.txt", "a", encoding="utf-8") as arquivo:
        
            arquivo.write(f"{"admin"}:{"Felipe"}:{"0000"}\n")
            arquivo.write(f"{"admin"}:{"Elias"}:{"1234"}\n")
            arquivo.write(f"{"admin"}:{"Ítalo"}:{"4321"}\n")
            arquivo.write(f"{"admin"}:{"Washington"}:{"1010"}\n")

        registrado = False

        #Procurando o usuário
        with open("login.txt", "r", encoding="utf-8") as arquivo:

            for linha in arquivo:

                if linha.strip():

                    permissao_registrada, usuario_registrado, senha_registrada = linha.strip().split(":")

                    if usuario == usuario_registrado:

                        senha_correta = senha_registrada

                        registrado = True

    #Se não estiver registrado
    if registrado == False:

        #Registrando uma senha
        senha = obter_senha("Digite sua senha: ")

        #Atribuindo a permissão do usuário
        pergunta = obter_sim_ou_nao("Administrador?\n")

        #Precisa saber a senha do admin
        if pergunta == True:

            permissao_do_usuario = obter_senha("Senha admin: ")

            if permissao_do_usuario == "9999":

                permissao_do_usuario = "admin"

            else:

                permissao_do_usuario = "usuario"

        else:

            permissao_do_usuario = "usuario"

        with open("login.txt", "a", encoding="utf-8") as arquivo:

            arquivo.write(f"{permissao_do_usuario}:{usuario}:{senha}\n")

        return usuario

    #Se estiver registrado
    if registrado == True:

        print()
        print("Usuário já registrado!")
        print()
        time.sleep(2)

        contador = 0

        while True:

            print('Digite "sair"')
            senha_do_usuario = obter_senha2("Senha: ")

            if senha_do_usuario == "sair":
                return "sair"

            if senha_do_usuario == senha_correta:
                print()
                print("Login efetuado com sucesso!")
                print()
                time.sleep(3)
                return usuario

            else:

                contador += 1
                
                restantes = 5 - contador

                if restantes == 0:
                    return False

                print()
                print("Senha incorreta!")
                print()
                print(f"Tentativas restantes: {restantes}")

