# Faça um algoritmo que leia 3 números e imprima o menor deles. 

n1 = int(input("Insira um número: "))
n2 = int(input("Insira outro número: "))
n3 = int(input("Insira outro número: "))

if (n1 and n2 > n3):
    print(f"o menor número dos três é {n3}")
elif (n3 and n2 > n1):
    print(f"o menor número dos três é {n1}")
else:
    print(f"{n2} é o menor dos três números")
