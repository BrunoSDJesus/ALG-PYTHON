'''
Questão 1: Média Salarial

Foi feita uma pesquisa com 10 trabalhadores na cidade de Três Lagoas para saber a média salarial de uma determinada região da cidade. Faça um programa em Python que receba o salário desses 10 trabalhadores, calcule a média salarial e apresente-a na tela.

'''
soma = 0

for i in range(10, 0, -1):
    salario = float(input("Insira o valor do seu salário: "))
    soma += salario
media = soma/10

print(f"A média salarial dos 10 trabalhadores é de R$ {media:.2f}")
    