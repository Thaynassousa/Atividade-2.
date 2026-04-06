#Leia um número e: Mostre se ele é par positivo, par negativo, impar positivo, impar negativo ou neutro

numero = int(input("Digite um número: "))
if numero == 0:
    print (" O número é neutro ")
elif numero > 0:
    if numero % 2 == 0:
        print ("Par positivo")
    else:
        print (" Ímpar positivo")
else:
    if numero % 2 == 0:
        print ("Par negativo")
    else:
        print ("ímpar negativo")
