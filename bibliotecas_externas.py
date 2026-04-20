import requests
import pandas as pd

# --- Tarefa 1: Usando Requests ---
print("--- TAREFA 1: REQUISIÇÃO HTTP COM REQUESTS ---")
url = "https://www.omdbapi.com/?t=Titanic&apikey=2e4b44b2"

try:
    resposta = requests.get(url)
    # Convertendo a resposta para o formato JSON (Dicionário Python)
    dados_filme = resposta.json()
    print("Dados do filme (JSON):")
    print(dados_filme)
    print(f"\nFilme: {dados_filme.get('Title')} | Ano: {dados_filme.get('Year')}")
except Exception as e:
    print(f"Erro na requisição: {e}")

print("-" * 30 + "\n")

# --- Tarefa 2: Usando Pandas ---
print("--- TAREFA 2: DATAFRAME COM PANDAS ---")

# Criando o dicionário inicial
dados_alunos = {
    "Nome": ["Ana", "João", "Maria"], 
    "Idade": [20, 25, 30]
}

# Convertendo para DataFrame
df = pd.DataFrame(dados_alunos)

print("DataFrame Inicial:")
print(df)
print("\n")

# --- Tarefa 3: Manipulação com Pandas ---
print("--- TAREFA 3: ADICIONANDO COLUNA ---")

# Adicionando a nova coluna
cidades = ["São Paulo", "Rio de Janeiro", "Belo Horizonte"]
df["Cidade"] = cidades

print("DataFrame Atualizado:")
print(df)