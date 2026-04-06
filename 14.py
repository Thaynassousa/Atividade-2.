#Leia um valor e: Converta para inteiro; Se for múltiplo de 3 → “Múltiplo de 3”; Senão → “Não é múltiplo”.

valor = int(input(" Digite um valor "))
if valor % 3 == 0:
    print ("Múltiplo de 3")
else: 
    print(" Não é múltiplo ")
