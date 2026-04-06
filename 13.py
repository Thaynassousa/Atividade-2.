#Leia um número e: Se for maior que 100 → mostre metade; Senão mostre o dobro

numero = float(input("Digite um número: "))
if numero > 100:
    resultado = numero / 2
    print(f"O número é maior que 100, então a metade é: {resultado}")
else:
    resultado = numero * 2
    print(f"O número não é maior que 100, então o dobro é: {resultado}")
