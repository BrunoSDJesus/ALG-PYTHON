# . Escreva um algoritmo para ler um valor e escrever a mensagem “É MAIOR
# QUE 10!” se o valor lido for maior que 10, ou escrever “NÃO É MAIOR QUE
# 10!” caso contrário.

num = int(input("Insira um número: "))
if num > 10:
    print(f"{num} É MAIOR QUE 10!")
else:
    print(f"{num} NÃO É MAIOR QUE 10!")        