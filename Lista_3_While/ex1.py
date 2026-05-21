"""
    Faça um programa em Python que leia um valor inteiro e positivo n, e calcule a
expressão abaixo. Após, imprima o resultado na tela.
Soma = 1 + 1/2 + 1/3 + 1/4 + ... + 1/n

"""

n = int(input("Insira um número: "))
i = 1
resultado = 0
while i <= n:
    resultado += (1/i)
    #soma += resultado
    #n+=1
    i+=1
print(f" Resultados : {resultado:.2f}")
