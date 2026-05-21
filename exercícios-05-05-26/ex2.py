i = 0
pessoas_voto = 0
pessoasN_voto = 0
while i != -1:
    opcao = int(input("Insira o n° 1 para ver sua situação de voto ou n° -1 para sair: "))
    if opcao == 1:
        idade = int(input("Insira sua idade: "))
        if idade >= 16 and idade < 18 or idade >= 65:
            print("Você pode decidir se deseja ou não votar nessa eleição. ")
            opcao2 = int(input("Insira o n° 1 para votar ou n° 2 para sair "))
            if opcao2 == 1:
                pessoas_voto += 1
            elif opcao2 == 2:
                pessoasN_voto += 1
            else: 
                print("Número não identificado detectado, tente novamente! ")
                break
        elif idade >= 18 and idade < 65:
            print("Você está apto a votar e é obrigado a votar! ")
            pessoas_voto += 1
            
        else: 
            print("Você não pode votar! ")
            pessoasN_voto += 1
            
    elif opcao == -1:
        break
    else: 
        print("Número não identificado detectado, tente novamente! ")
        break
    
print(f"Total de pessoas que votaram {pessoas_voto}")
print(f"Total de pessoas que não votaram {pessoasN_voto}")