# numero1 = 15
# numero2 = 7
# soma = numero1 + numero2
# print(soma)

# PI = 3.14159
# raio = 5
# area = PI * raio * raio
# print(area)

# nome = input("Digite seu nome: ")
# idade = input("Digite sua idade: ")
# print("Olá, "+nome+"! Você tem "+idade+" anos.")

nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))
altura = float(input("Digite sua altura: "))
cidade = input("Digite sua cidade: ")
peso = float(input("Digite seu peso: "))
imc = peso / (altura * altura)

print(f"Bem vindo, {nome}! Da cidade {cidade}. Sua idade é {idade}, e seu IMC é {imc:.2f}")