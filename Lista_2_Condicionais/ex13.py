# Faça um algoritmo equivalente ao último exercício, isto é, que leia 5 números e
# imprima quantos números são maiores que 100, quantos números são menores 

n = 0


for i in range(5):
    num = int(input("Digite um número: "))
    if num >= 100 or num <= 100:
        n += 1
   
        
print(f"{n}")