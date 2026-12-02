salario = 0
dividas_acumuladas = 0
opcao = 0


def menu():
    print("================================")
    print("       ARCA SYSTEM V0.4")
    print("================================")
    print("[1] Cadastrar salário")
    print("[2] Cadastrar dívidas")
    print("[3] Consultar saldo")
    print("[4] Sair do sistema")


def cadastrar_salario():
    salario
    salario = float(input("Digite seu salário: R$ "))
    print(f"Salário cadastrado: R$ {salario:.2f}")
    return salario


def cadastrar_dividas():
    dividas_acumuladas
    total_dividas = 0

    quantidade_dividas = int(input("Quantas dívidas deseja cadastrar? "))

    for contador in range(1, quantidade_dividas + 1):
        divida = float(input(f"Digite o valor da dívida {contador}: R$ "))
        total_dividas = total_dividas + divida

    print("Dívidas cadastradas com sucesso!")
    print(f"Total das dívidas: R$ {total_dividas:.2f}")
    return total_dividas


def consultar_saldo(salario, dividas_acumuladas):
    saldo = salario - dividas_acumuladas

    print(f"Salário: R$ {salario:.2f}")
    print(f"Dívidas: R$ {dividas_acumuladas:.2f}")
    print(f"Saldo disponível: R$ {saldo:.2f}")

    if saldo < 0:
        print("Situação financeira: Negativa")
    elif saldo > 0:
        print("Situação financeira: Positiva")
    else:
        print("Situação financeira: Zerada")
    return saldo


print("Olá, bem-vindo ao sistema ARCA")

while opcao != 4:
    menu()

    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        salario = cadastrar_salario()
    elif opcao == 2:
        dividas_acumuladas = cadastrar_dividas()

    elif opcao == 3:
        saldo = consultar_saldo(salario, dividas_acumuladas)

    elif opcao == 4:
        print("Sair do sistema")

    else:
        print("Opção inválida. Tente novamente.")
