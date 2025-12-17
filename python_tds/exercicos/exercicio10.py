saldo_atual = 0
nome_usuario = input("Digite seu nome para começar: ")
print(f"Bem-vindo ao sistema, {nome_usuario}!")
while True:
    print("1 - Ver meu saldo")
    print("2 - Sacar dinheiro")
    print("3 - Depositar dinheiro")  
    print("4 - Sair do programa")    
    try:
        opcao = int(input("Digite o número da opção: "))
    except ValueError:
        print("Por favor, digite apenas números.")
        continue
    if opcao == 1:
        print(f"Seu saldo atual é: R$ {saldo_atual:.2f}")
    elif opcao == 2:
        valor_saque = float(input("Quanto você quer sacar? R$ "))
        if valor_saque > saldo_atual:
            print("ERRO: Você não tem todo esse dinheiro!")
        elif valor_saque <= 0:
            print("Valor inválido. O saque deve ser positivo.")
        else:
            saldo_atual = saldo_atual - valor_saque
            print(f"Saque realizado! Você sacou R$ {valor_saque:.2f}")
            print(f"Agora sobrou: R$ {saldo_atual:.2f}")
    elif opcao == 3:
        valor_deposito = float(input("Quanto você quer depositar? R$ "))

        if valor_deposito > 0:
            saldo_atual = saldo_atual + valor_deposito
            print(f"Sucesso! Você depositou R$ {valor_deposito:.2f}")
            print(f"Seu novo saldo é: R$ {saldo_atual:.2f}")
        else:
            print("Erro: O valor do depósito deve ser maior que zero.")
    elif opcao == 4: 
        print("Saindo do sistema... Tchau!")
        break
    else:
        print("Opção inválida, tente de novo.")