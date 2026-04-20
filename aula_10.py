# #  --------------- Exercício 1

# produtos = (("Maçã", 3.50, 4), ("Leite", 4.20, 2), ("Pão", 2.50, 6), ("Ovos", 0.80, 12))

# print("------------------ Bem vindo ao Mercado ------------------")

# while True:
#     selec = input("Para ver produtos digite: Produto | Para comprar digite: Comprar: | Para sair digite: Sair\n").lower().strip()

#     if selec == "sair":
#         break

#     elif selec == "produto":
#         for nome, _, _ in produtos:
#             print(nome)

#     elif selec == "comprar":
#         item = input("Digite o nome do ítem que quer comprar: ")
#         achou = False

#         for i in produtos:
#             if i[0] == item:
#                 total = i[1] * i[2]
#                 print(f"Você buscou {item}, o preço total do estoque é de R${total:.2f}")
#                 achou = True
#                 break

#     else:
#         print("Comando inválido, por favor digite um comando válido!\n")


# #  --------------- Exercício 2

# def separa (texto):
#     dividido = texto.split()
#     return dividido

# def contar (lista):
#     contagem = {}
#     for i in lista:
#         if i in contagem:
#             contagem[i] += 1
#         else:
#             contagem[i] = 1
#     return contagem


# texto = "maçã banana laranja maçã pera banana laranja laranja"

# separado = separa(texto)

# cont = contar(separado)


# #  --------------- Exercício 3

# def par(lista):
#     par = []
#     for i in lista:
#         if i % 2 == 0:
#             par.append(i)
#     return par

# numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# pares = par(numeros)
# print(pares)

# #  --------------- Exercício 4
alunos = []
def cadastro (nome, nota, idade):
    aluno = (nome,nota,idade)
    alunos.append(aluno)
    return aluno

def maiorNota ():
    if alunos:
        maior = max(alunos, key=lambda x:x[1])
        print(f"O aluno com a maior nota é {maior[0]}, com a nota {maior[1]}")
    else:
        print("Nenhum aluno cadastrado")

def todosAlunos ():
    if alunos:    
        for i in alunos:
            print(f"Nome: {i[0]}, Nota: {i[1]}, idade {i[2]}")
    else:
        print("Nenhum aluno cadastrado")


print("----------------------- Bem vindo ao Cadastro de aluno -----------------------")

while True:

    selec = input('Cadastro de aluno - Cadastro | Ver alunos - Ver | Para sair - Sair\n').lower()

    if selec == "sair":
        break

    elif selec == "cadastro":
        nome = input('Digite o nome do aluno:\n')
        nota = float(input('Digite a nota do aluno:\n'))
        idade = int(input('Digite a idade do aluno:\n'))
        cadestrei = cadastro(nome,nota,idade)
        print(f"Cadastro realizado com sucesso\n {cadestrei}")

    elif selec == "ver":
        ver = input('Deseja ver o aluno com maior nota - Maior | Deseja ver todos os alunos - Todos | Deseja sair - Sair\n').lower()

        if ver == "sair":
            break
        elif ver == "maior":
            maiorNota()

        elif ver == "todos":
            todosAlunos()
        else:
            print('Comando inválido, digite um comando válido\n')
