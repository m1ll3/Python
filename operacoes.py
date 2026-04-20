def soma(x,y):
    return x + y

def subtrai(x,y):
    return x - y

def multiplica(x,y):    
    return x * y

def divide(x,y):
    if y == 0:
        return "Erro divisão por 0 não existe"
    return x/y

def raiz(x):
    if x < 0:
        return "Não existe raiz real para número negativo"
    return x ** 0.5