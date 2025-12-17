n = int(input("Quantos números você deseja informar? "))
soma = 0
for i in range(n):
    numero = float(input(f"Digite o {i+1}º número: "))
    soma = soma + numero
media = soma / n


print(f"A média aritmética dos {n} números é: {media}")