
# notas = [0.0, 0.0, 0.0, 0.0]
# quantidade_alunos = 4

# for i in range(quantidade_alunos):
#     notas[i] = float(input(f"Informe a nota do aluno {i+1}:"))
#     #está atribuindi um valor para o item da lista
    
# soma_notas = 0.0

# for i in range(quantidade_alunos):
#     soma_notas += notas[i]
#     #pegando o valor do item da lista
    
# media_turma = soma_notas / quantidade_alunos
# print(f"\nA média da turma foi: {media_turma:.2f}")

# alunos_acima = 0

# for i in range(quantidade_alunos):
#     if notas[i] >= media_turma:
#         #pode usar o item da lista com um if
#         alunos_acima += 1
        
# # print(f"Quantidade de alunos na média ouc acima da média: {alunos_acima}")

carrinho = []

while True:
    produto = input("Inform o nome do produto: ")
    #. lower() passa tudo para minúsculo

    #. upper() passa tudo para maiúsculo
    
    if produto.lower() == 'sair':
        break
    
    # append adiciona o item no fim da lista
    
    carrinho.append(produto)
    
print("\n--- Itens no seu carrinho ---")

#len retorna o tamanho da lista ou do objeto se for outro tipo

tamanho_carrinho = len(carrinho)

for i in range(tamanho_carrinho):
    print(f"Posição [{i}] -> Produto: {carrinho[i]}")
    
    
    
    
bicicletas = ['trek', 'cannoble', 'redline', 'specialized']

for item in bicicletas:
    print(item)
    
print(bicicletas[-1].upper)
print(bicicletas[-3].title) #numero negativo acessa os ultimos elementos da lista
print(bicicletas[-2].lower)



bicicletas.insert(0, 'bruno') #adiciona item na posição indicada
print(bicicletas[0])


del bicicletas[1] #remove item da posição indicada
print(bicicletas) 

bicicletas_popped = bicicletas.pop() #remove o ultimo item da lista

print(bicicletas)
print(bicicletas_popped)

bicicletas_popped = bicicletas.pop(1) #remova na posiçao indicada pelo indicie assim como o del

bicicletas.remove('redline') #remove o item pelo nome ao invés do índice.

nomes = ['ana', 'ronaldo', 'neymar']

print(max.nomes) #pega o maior item em caractere/numero
print(min.nomes) #pega o menor item em caractere/numero
print(sum.nomes) #soma todos os itens
print(sorted.nomes) #lista em ordem crescente