animais = []
protocolo_atual = 1


def cadastrar():
    global protocolo_atual
    
    nome = input("Digite o nome do animal: ")
    raca = input("Digite a raça do animal: ")
    idade = int(input("Digite a idade do animal: "))

    animal = {
        "protocolo": protocolo_atual,
        "nome": nome,
        "raca": raca,
        "idade": idade
    }

    animais.append(animal)
    print("\nAnimal cadastrado com sucesso!")

    protocolo_atual += 1


def listar():
    if len(animais) == 0:
        print("\nNenhum animal cadastrado.")
        return

    for animal in animais:
        print("\n" + "<" * 20)
        print("Protocolo:", animal["protocolo"])
        print("Nome:", animal["nome"])
        print("Raça:", animal["raca"])
        print("Idade:", animal["idade"])
        print(">" * 20)


def excluir():
    protocolo = int(input("Digite o protocolo do animal que deseja excluir: "))

    for animal in animais:
        if animal["protocolo"] == protocolo:
            animais.remove(animal)
            print("Animal excluído com sucesso!")
            return

    print("Protocolo não encontrado.")


while True:

    print("\n---- Sistema Veterinário ----\n")
    print("1 - Cadastrar animal")
    print("2 - Listar animais")
    print("3 - Excluir animal")
    print("4 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        cadastrar()

    elif opcao == "2":
        listar()

    elif opcao == "3":
        excluir()

    elif opcao == "4":
        print("Encerrando sistema...")
        break

    else:
        print("Opção inválida.")