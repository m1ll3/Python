# vendedores = {
#     "Ana": 10, 
#     "Bruno": 15, 
#     "Carla": 8
# }
# print(vendedores)
# vendedores["Pedro"] = 12
# print(vendedores)
# del vendedores["Carla"]
# print(vendedores)
# total = sum(vendedores.values())
# print(total)

# populacoes = {
#     "Brasil": 215000000,
#     "China": 1400000000,
#     "EUA": 333000000, 
#     "Índia": 1220000000
#     } 

# paisMax = ""
# popMax = 0

# for chave, valor in populacoes.items():
#     if valor > popMax:
#         paisMax = chave
#         popMax = valor

# print(f'O país com a maior população é: {paisMax} com {popMax} habitantes.')

# compradoresJaneiro = {"João", "Maria", "Ana", "Carlos"} 
# compradores_fevereiro = {"Ana", "Pedro", "João", "Juliana"}

# print("Os compradores de Janeiro são: ", compradoresJaneiro - compradores_fevereiro)

# alunos = {}

# print("--- Sistema de Cadastro de Alunos ---")
# print("(Digite 'sair' no nome do aluno para encerrar o programa)")

# while True:
#     nomeAluno = input("Digite o nome do aluno: ").strip().lower()

#     if nomeAluno == "sair":
#         break

#     materias = {}

#     while True:
#         materia = input("Digite o nome da matéria, ou digite SAIR: ").strip().lower()

#         if materia == "sair":
#             break
        
#         try:
#             nota = float(input("Digite a nota da matéria: "))
#             materias[materia] = nota

#         except ValueError:
#             print("Erro: Digite um valor numérico válido para a nota, user '.' em vez','")
        
#     alunos[nomeAluno] = materias

# print(alunos)

# notas_brutas = [8.5, 9.0, 7.5, 8.0, 6.5, 9.0, 10.0, 5.0, 8.5]

# notasAprovadas = [n for n in notas_brutas if n >= 7]

# media = sum(notasAprovadas)/len(notasAprovadas)

# print(f"A média das notas é : {media:.2f}")
