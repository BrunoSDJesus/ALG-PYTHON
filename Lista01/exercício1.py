
"""
Exercício 1 de algoritmo, ler dois números e realizar operações aritméticas, soma, subtração, multiplicação e divisão, e imprimir os resultados.
"""
def calcular():
    resultados = []
    resultados.append(num1 + num2)
    resultados.append(num1 - num2)
    resultados.append(num1 * num2)
    resultados.append(num1 / num2)
    resultados.append(num1**num2)
    resultados.append(num1 % num2)
    return resultados




while True:
    try:
        num1 = int(input("\n Digite um número: "))
        num2 = int(input("\n Digite outro número: "))


        if num2 == 0:
            print(
                "\n Não é possível dividir um número por zero, insira outro número, por favor! "
            )
            continue
        break
    except ValueError:
        print("\n Insira um valor válido, por favor! ")


resultados = calcular()


operacoes = ["soma", "subtração", "multiplicação", "divisão", "potenciação", "módulo"]


for operacao, resultado in zip(operacoes, resultados):
    if isinstance(resultado, int):


        if resultado % 2 == 0:
            tipo = "par"
        else:
            tipo = "ímpar"
        print("Resultado da", operacao, "=", resultado, "número do tipo:", tipo)
    else:
        print(
            "Resultado da",
            operacao,
            "=",
            resultado,
            "possui o tipo: ",
            tipo,
            "e é um número decimal.",
        )



