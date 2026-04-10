# listaCompras = []

# # Loop principal simplificado
# while True:
#     comando = input("\n[ADICIONAR] | [REMOVER] | [VER] | [NO] para SAIR: ").lower()

#     if comando == "no":
#         break
    
#     # Bloco para ADICIONAR
#     if comando == "adicionar":
#         while True:
#             item = input("Item para ADICIONAR (ou 'VOLTAR'): ").lower()
#             if item == "voltar" or item == "no":
#                 break
#             listaCompras.append(item)
#             print(f"-> {item} adicionado!")

#     # Bloco para REMOVER
#     elif comando == "remover":
#         while True:
#             if not listaCompras:
#                 print("A lista está vazia.")
#                 break
            
#             print(f"Lista atual: {listaCompras}")
#             item = input("Item para REMOVER (ou 'VOLTAR'): ").lower()
            
#             if item == "voltar" or item == "no":
#                 break
            
#             if item in listaCompras:
#                 listaCompras.remove(item)
#                 print(f"-> {item} removido!")
#             else:
#                 print(f"Erro: '{item}' não está na lista.")

# print(f"\nLista Final: {listaCompras}")
# print("Obrigado por usar a lista de compras.")

# feira = ("limão","laranja","maça","banana","tomate")

# while True:
#     comando = input("\n[VERIFICAR, para verificar se tem uma fruta específica]\n[MOSTRAR, para mostrar a lista de todas as frutas e legumes]\n[SAIR, para sair]\n").lower()
    
#     if comando == "sair":
#         break
#     elif comando == "verificar":
#         item = input("Qual o nome da fruta/legume que você quer verificar: ")
#         if item in feira:
#             print("\n Essa fruta/legume tem na feira.")
#         else:
#             print("\n Não tem essa fruta/legume na feira.")
#     elif comando == "mostrar":
#         print(feira)

# print("Obrigado por vir a feira!")



# 1. Preparação das listas
# nomes = []
# notas = []

# print("--- Cadastro de Alunos ---")

# # 2. Cadastro de dados usando Loop for com range()
# for i in range(3):
#     nome = input(f"Digite o nome do {i+1}º aluno: ")
    
#     # Validação simples da nota (0 a 10)
#     while True:
#         nota = float(input(f"Digite a nota de {nome} (0 a 10): "))
#         if 0 <= nota <= 10:
#             break
#         print("Nota inválida! Digite um valor entre 0 e 10.")
    
#     nomes.append(nome)
#     notas.append(nota)

# # 3. Relatório Final
# print("\n" + "="*30)
# print(f"{'Nome':<12} {'Nota':<6} {'Situação'}")
# print("-" * 30)

# # Processamento e exibição usando loop
# for i in range(3):
#     nome_aluno = nomes[i]
#     nota_aluna = notas[i]
    
#     # Estruturas condicionais para classificar situações
#     if nota_aluna >= 7:
#         situacao = "Aprovado"
#     elif nota_aluna >= 5:
#         situacao = "Recuperação"
#     else:
#         situacao = "Reprovado"
    
#     # Formatação de saída com espaçamento adequado
#     print(f"{nome_aluno:<12} {nota_aluna:<6.1f} {situacao}")

# print("="*30)

# temperaturas = [30, 32, 31, 28, 29]
# somaTotal = 0

# for t in temperaturas:
#     somaTotal += t

# quantidade = len(temperaturas)
# media = somaTotal/quantidade
# print(f"A soma das temperaturas é {media:.2f}ºC")



# revisão
# vendedor = {"Ana": 10, "Bruno": 15, "Carla": 8}
# vendedor["Pedro"]= 12
# print(vendedor)
# del vendedor["Carla"]
# print(vendedor)
# tot = sum(vendedor.values())
# print(tot)

# compradores_janeiro = {"João", "Maria", "Ana", "Carlos"}
# compradores_fevereiro = {"Ana", "Pedro", "João", "Juliana"}
# resultado = compradores_janeiro - compradores_fevereiro
# print(resultado)

alunos = {}
while True:
    materias = {}
    recebe = input("Bem vindo ao cadastro de alunos \nCADASTRAR ALUNO - ADICIONAR | REMOVER ALUNO - REMOVER | VER ALUNOS - VER | SAIR ").lower()

    if recebe == "no":
        break

    elif recebe == "adicionar":
        while True:
            materia = input("Digite o nome da matéria ou digite SAIR: ").lower().strip()
            if materia == "sair":
                break
            try:
                nota = float(input("Digite a nota da matéria: "))
                materias[materia] = nota

            except ValueError:  
                print("Digite uma nota válida.")
        alunos[aluno] = materias
    elif recebe == "remover":
        aluno = input("Digite o Nome do aluno que deseja remover ou digite SAIR: ").lower().strip()

print(alunos)

notaAprovada = [n for n in nota if n>=7]
media = sum(notaAprovada)/len(notaAprovada)
print(f'A média das notas é: {media:.2f}')