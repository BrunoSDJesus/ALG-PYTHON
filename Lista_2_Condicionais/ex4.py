# Faça um algoritmo que leia 3 números e imprima os 2 menores deles. 


n1 = int(input("Insira um número: "))
n2 = int(input("Insira outro número: "))
n3 = int(input("Insira outro número: "))

if (n1 > n2 and n1 > n3):
    print(f"os dois menores números são {n2} e {n3}")
elif (n2 > n1 and n2 > n3):
    print(f"os dois menores números são {n1} e {n3}")
else:
    print(f"os dois menores números são {n1} e {n2}")

