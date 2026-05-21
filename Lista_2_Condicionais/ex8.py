# Escreva um algoritmo para ler o ano atual e o ano de nascimento de uma pessoa.
# Escrever uma mensagem que diga se ela poderá ou não votar este ano

ano = int(input("Insira o ano atual: "))
idade = int(input("Insira o ano em que você nasceu: "))
   
result = (ano - idade)

if result >= 16:
    print("Você está permitido a votar no bolsonaro")
else: 
    print("Você está permitido a torcer pelo bolsonaro mas não pode votar ainda")
