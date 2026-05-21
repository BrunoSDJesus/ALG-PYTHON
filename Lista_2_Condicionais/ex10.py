# Uma pessoa é obrigada a realizar o alistamento no exército brasileiro se for do
# sexo masculino e tiver 18 anos. Faça um programa que verifique se o usuário do
# seu programa precisará passar pelo processo de alistamento ou não

sexo = int(input("Digite 1 ou 2, para sexo masculino ou feminino respectivamente: "))
idade = int(input("Insira sua idade: "))
if sexo == 1 and idade >= 18:
    print("Você precisará passar pelo processo de alistamento!")
else:
    print("Você não precisa se alistar!")