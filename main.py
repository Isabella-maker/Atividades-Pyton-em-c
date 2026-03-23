# Calculadora de vários números

quantidade = int(input("Quantos números você deseja digitar? "))

numeros = []

for i in range(quantidade):
    num = float(input(f"Digite o {i+1}º número: "))
    numeros.append(num)

# Cálculos
soma = sum(numeros)
media = soma / quantidade
maior = max(numeros)
menor = min(numeros)

# Resultados
print("\nResultados:")
print("Soma total:", soma)
print("Média:", media)
print("Maior número:", maior)
print("Menor número:", menor)