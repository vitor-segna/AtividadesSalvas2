print(list (range (10, 16))) 
print(list(range (10, 16, 2)))
print(list(range (16, 10, -1)))
print(list(range (16, 10, -2)))

#estrutura for
soma = 0 
for termo in range(1, 11):
    soma += termo
print(soma)    

#laço de repetição usando range
for i in range(5):
    print('Olá')


#laço de repetição usando o break
print('Operação de Divisão')
while True:
    n1 = int(input('Informe o primeiro número: '))
    n2 = int(input('informe o segundo número: '))
    if n2 == 0 :
       print('Divisor não pode ser 0.')
       break
    print(f"{n1} / {n2} = {(n1/n2):.2f}")
    print('Fim da Operação de Divisão')      