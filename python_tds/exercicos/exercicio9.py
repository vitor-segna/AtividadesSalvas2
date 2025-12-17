print('Bem-Vindo(a), ao nosso sistema de caixa eletrônica')
print('Digite a sua senha, lembrando que se errar mais de 2 vezes seu cartão será BLOQUEADO')
senha = 12345
chances = 2

while chances >= 0:
    tentativa = int(input('Digite sua senha: '))
    if tentativa == senha:
        print('Acesso permitido')
        break
    else:
        chances -= 1
        if chances < 0:
            print('Infelizmente a sua senha foi Bloqueada😭')
        else:
            print('Sua senha digitada está incorreta, ', chances, 'Tentativas')