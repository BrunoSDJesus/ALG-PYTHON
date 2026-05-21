# Faça um algoritmo que leia 4 números e imprima o menor deles. Use apenas 2
# variáveis no seu algoritmo

n1 = int(input("Insira um número: "))
memoria = n1
n1 = int(input("Insira um número: "))
if (n1 < memoria):
    memoria = n1
n1 = int(input("Insira um número: "))
if (memoria > n1):
    memoria = n1
n1 = int(input("Insira um número: "))
if (n1 < memoria):
    memoria = n1
print(f"O menor número dos quatros é {memoria}")
    