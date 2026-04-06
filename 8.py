#Leia um número e: Se for positivo, mostre a raiz aproximada (use **0.5); Caso contrário, informe “Número inválido”
num = int(input("digite um número "))
if num > 0:
    raiz = num **0.5
    print ("Raiz aproximada: " , raiz)
else: 
    print ("Número inválido")
