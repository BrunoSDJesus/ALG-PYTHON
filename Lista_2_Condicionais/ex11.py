# Faça um programa que apresente o quadrado de todo número par que ele recebe.
# Exemplo: Entrada: 8 - Processamento: é par? Então imprima 8x8 - Saída: 64

num = int(input("Insira um número: "))
if num % 2 == 0:
    quadrado = num * num
    print(f"o quadrado do número {num} é {quadrado}")
else:
    print("Número ímpar identificado: ")