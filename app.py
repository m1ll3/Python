from operacoes import soma
from operacoes import subtrai
from operacoes import divide
from operacoes import multiplica
from operacoes import raiz

numeroUm = float(input("Digíte o primeiro número: \n"))
numeroDois = float(input("Digite o segundo número: \n"))
somou = soma(numeroUm,numeroDois)
subtraiu = subtrai(numeroUm,numeroDois)
dividiu = divide(numeroUm,numeroDois)
miltiplicou = multiplica(numeroUm,numeroDois)
raizes = raiz(numeroUm)
raizess = raiz(numeroDois)
print(f"A soma é {somou}, subtração {subtraiu}, multiplacação é {miltiplicou}, a divisão é {dividiu}, a raiz do primeiro número é {raizes:.2f} e a rais do segundo número é {raizess:.2f}.")