quantidade_pares = 0
print("Digite 5 números inteiros positivos abaixo:")

for i in range(5):
    numero = int(input(f"Digite o {i+1}º número: "))

    if numero % 2 == 0:
        quantidade_pares = quantidade_pares + 1

print(f"Você digitou {quantidade_pares} números pares.")