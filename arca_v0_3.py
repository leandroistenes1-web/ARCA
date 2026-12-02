salario = 0
dividas_acumuladas = 0
opcao = 0
print("Olá, bem-vindo ao sistema ARCA")
while opcao != 4:
    # Apresentação do sistema
    print("================================")
    print("       ARCA SYSTEM V0.3")
    print("================================")

    # Menu principal
    print("[1] Cadastrar salário")
    print("[2] Cadastrar dívidas")
    print("[3] Consultar saldo")
    print("[4] Sair do sistema")

    # Recebe a opção do usuário
    opcao = int(input("Escolha uma opção: "))

    # Cadastro de salário
    if opcao == 1:
        salario = float(input("Digite seu salário: R$ "))
        print(f"Salário cadastrado: R$ {salario:.2f}")

    # Cadastro de dívidas
    elif opcao == 2:
        contador = 1
        dividas_acumuladas = 0

        quantidade_dividas = int(input("Quantas dívidas deseja cadastrar? "))

        while contador <= quantidade_dividas:
            divida = float(input(f"Digite o valor da dívida {contador}: R$ "))

            dividas_acumuladas = dividas_acumuladas + divida

            contador = contador + 1

        print("Dívidas cadastradas com sucesso!")
        print(f"Total das dívidas: R$ {dividas_acumuladas:.2f}")

    # Consulta de saldo
    elif opcao == 3:
        print("Consultar saldo")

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
    # Encerramento do sistema
    elif opcao == 4:
        print("Sair do sistema")

    # Tratamento de opção inválida
    else:
        print("Opção inválida. Tente novamente.")
