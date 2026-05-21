# Faça um algoritmo que leia 5 números e imprima quantos números menores que
# 17 e maiores que 10 foram digitados. 

n = 0
o = 0

for i in range(5):
    num = int(input("Digite um número: "))
    if num < 17:
        n += 1
    if num > 10:
        o += 1
        
print(f"Dentre os 5 inputs, foram dados {n} número(s) menor(es) que 17 e {o} número(s) maior(es) que 10")