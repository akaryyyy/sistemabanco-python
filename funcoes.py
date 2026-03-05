def cadastro_usuario():

    nome = input("Digite seu nome completo: ")
    cpf = input("Digite seu CPF: ")
    data_de_nascimento = input("Digite sua data de nascimento (DD/MM/AAAA): ")

    if len(cpf) != 11:
        print("CPF inválido. O CPF deve conter 11 dígitos.")
        return 'cpf-invalido'
    else:
        conta = {
            'nome': nome,
            'cpf': cpf,
            'data_de_nascimento': data_de_nascimento,
            'saldo': 0,
            'historico': []
        }

        return conta
    
def menu_opcoes():
    print("--- Menu de Opções ---")
    print("[1] Depositar")
    print("[2] Sacar")
    print("[3] Verificar Saldo")
    print("[4] Verificar Extrato")
    print("[5] Sair")

def depositar(conta):

    valor = input("Digite o valor a ser depositado: R$ ")

    if not valor.isdigit():
        print("Valor inválido. Por favor, digite apenas números inteiros.")
        return
    
    valor_int = int(valor)

    if valor_int <= 0:
        print("Valor inválido. O valor deve ser maior R$ 0.")
        return
    
    conta["saldo"] += valor_int
    conta["historico"].append(f"Depósito + R$ {valor_int}")
    print(f"Depósito de R$ {valor_int} realizado com sucesso!")

def verificar_saldo(conta):
    print(f"Saldo atual: R$ {conta['saldo']}")

def sacar(conta):

    valor = input("Digite o valor a ser sacado: R$ ")

    # Se o usuario digitar 100 > true
    # Se o usuario digitar 100b > false
    if not valor.isdigit():
        print("Valor inválido. Por favor, digite apenas números inteiros.")
        return
    
    valor_int = int(valor)

    if valor_int <= 0 or valor_int > conta["saldo"]:
        print("Digite um valor válido.")
        return
    
    conta["saldo"] -= valor_int
    conta["historico"].append(f"Saque - R$ {valor_int}")
    print(f"Saque de R$ {valor_int} realizado com sucesso!")

def mostrar_extrato(conta):
    if len(conta["historico"]) <= 0:
        print("Nenhuma movimentação registrada.")
    else:
        for registro in conta["historico"]:
            print(f"Seu extrato: {registro}")             