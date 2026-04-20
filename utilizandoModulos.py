import math
import random
import datetime
import os

print("--- TAREFA MATH ---")
num = int(input("Digite um número inteiro: "))
fat = math.factorial(num)
raiz = math.sqrt(num)
print(f"O fatorial de {num} é: {fat}")
print(f"A raiz quadrada de {num} é: {raiz:.2f}\n")

print("--- TAREFA RANDOM ---")
nomes = ["Mille", "Arthur", "Beatriz", "Selûne", "Odoltilia"]
sorteado = random.choice(nomes)
print(f"O nome sorteado da lista foi: {sorteado}\n")

print("--- TAREFA DATETIME ---")
agora = datetime.datetime.now()
print(f"Data e hora atuais: {agora.strftime('%d/%m/%Y %H:%M:%S')}")
print(f"Ano atual: {agora.year}\n")

print("--- TAREFA OS ---")
diretorio_atual = os.getcwd()
print(f"O diretório atual é: {diretorio_atual}")

nome_pasta = "resultado_modulos"
if not os.path.exists(nome_pasta):
    os.mkdir(nome_pasta)
    print(f"Pasta '{nome_pasta}' criada com sucesso!")
else:
    print(f"A pasta '{nome_pasta}' já existe.")