# def transacao(saldo, saque):
#     if saldo >= saque:
#         resultado = saldo - saque
#         print(f"Saque de R${saque} efetuado com sucesso, seu saldo atual é R${resultado}")
#         return resultado
#     else:
#         print("Saldo insuficiente, por favor deposite dinheiro na conta antes de tentar fazer um saque")
#         return saldo

# saldo = float(input("Qual o saldo da sua conta?\n"))
# saque = float(input("Qual o saque que você quer fazer?"))
# transacao(saldo,saque)

# def area(largura, altura=1):
#     area = largura*altura
#     print(f"A área é {area:.2f}")
#     return area

# largura = float(input("Qual a largura da área que quer calcular: "))
# altura = float(input("Qual a altura da área que quer calcular: "))
# area(largura,altura)

# def cadastro(**kwargs):
#     print("--- Dados do Cadastro ---")
#     for chave, valor in kwargs.items():
#         print(f"{chave.title()}: {valor}")

# # Chamando a função com os dados solicitados
# cadastro(nome="Mille", idade=25, cidade="Recife")

# def media(x,y,z):
#     resultado = (x + y + z) / 3
#     return resultado

# mediaFinal = media(2,4,7)
# print(mediaFinal)

# def desconto(x):
#     resultado = x * 0.9
#     return resultado

# preco = desconto(39)
# print(preco)