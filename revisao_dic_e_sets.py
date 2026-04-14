produtos = ["arroz", "feijão", "macarrão"]
tupla = (5.50, 7.20, 4.30)

while True:
    item = input("Qual o nome do item que você quer verificar o preço? \n eu digite sair").lower().strip

    if item == "sair":
        break
    try:
        for i in produtos:
            print 