salario = 0
dividas = []
opcao = 0


def menu():
    print("================================")
    print("       ARCA SYSTEM V0.5")
    print("================================")
    print("[1] Cadastrar salário")
    print("[2] Cadastrar dívidas")
    print("[3] Consultar saldo")
    print("[4] Remover dívida")
    print("[5] Atualizar dívida")
    print("[6] Exibir dívidas cadastradas")
    print("[7] Sair do sistema")


def cadastrar_salario():
    salario = float(input("Digite seu salário: R$ "))
    print(f"Salário cadastrado: R$ {salario:.2f}")
    return salario


def cadastrar_dividas():
    dividas = []

    quantidade_dividas = int(input("Quantas dívidas deseja cadastrar? "))

    for contador in range(1, quantidade_dividas + 1):
        divida = float(input(f"Digite o valor da dívida {contador}: R$ "))
        nome_divida = input(f"Digite o nome da dívida {contador}: ")
        dividas.append([nome_divida, divida])

    print("Dívidas cadastradas com sucesso!")
    print(f"Total das dívidas: R$ {sum(divida[1] for divida in dividas):.2f}")
    return dividas


def exibir_dividas(dividas):
    print("=====Dívidas cadastradas=====")
    total_dividas = 0
    quantidade_dividas = 1

    for nome_divida, valor_divida in dividas:
        total_dividas += valor_divida
        print(f"[{quantidade_dividas}] {nome_divida}: R$ {valor_divida:.2f}")
        quantidade_dividas += 1
    print(f"Total das dívidas: R$ {total_dividas:.2f}")
    print(f"Quantidade de dívidas cadastradas: {quantidade_dividas - 1}")


def remover_divida(dividas):
    print("=====Remover dívida cadastrada=====")
    exibir_dividas(dividas)
    escolha = int(input("Digite o número da dívida que deseja remover: "))
    if 1 <= escolha <= len(dividas):
        divida_removida = dividas.pop(escolha - 1)
        print(f"Dívida '{divida_removida[0]}' removida com sucesso!")
    else:
        print("Opção inválida. Nenhuma dívida foi removida.")


def atualizar_divida(dividas):
    print("=====Atualizar dívida cadastrada=====")
    exibir_dividas(dividas)
    escolha = int(input("Digite o número da dívida que deseja atualizar: "))
    if 1 <= escolha <= len(dividas):
        divida_atualizada = dividas[escolha - 1]
        novo_nome = input(
            f"Digite o novo nome para a dívida '{divida_atualizada[0]}': "
        )
        divida_atualizada[0] = novo_nome
        novo_valor = float(
            input(f"Digite o novo valor para a dívida '{divida_atualizada[0]}': R$ ")
        )
        divida_atualizada[1] = novo_valor
        print(f"Dívida '{divida_atualizada[0]}' atualizada com sucesso!")
    else:
        print("Opção inválida. Nenhuma dívida foi atualizada.")


def calcular_dividas(dividas):
    total_dividas = sum(divida[1] for divida in dividas)
    return total_dividas


def consultar_saldo(salario, dividas):
    total_dividas = calcular_dividas(dividas)
    saldo = salario - total_dividas

    print(f"Seu saldo atual é: R$ {saldo:.2f}")

    if saldo < 0:
        print("Atenção! Seu saldo está negativo.")
    elif saldo == 0:
        print("Seu saldo está zerado.")
    else:
        print("Seu saldo está positivo.")

    return saldo


print("Olá, bem-vindo ao sistema ARCA")

while opcao != 7:
    menu()

    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        salario = cadastrar_salario()
    elif opcao == 2:
        dividas = cadastrar_dividas()

    elif opcao == 3:
        saldo = consultar_saldo(salario, dividas)

    elif opcao == 4:
        remover_divida(dividas)
    elif opcao == 5:
        atualizar_divida(dividas)
    elif opcao == 6:
        exibir_dividas(dividas)
    elif opcao == 7:
        print("Sair do sistema")

    else:
        print("Opção inválida. Tente novamente.")
