"""

programa adulto

Este programa pergunta a idade de uma pessoa. Se a pessoa for maior de 18 anos, po programa imprime na tela "oi voce é um adulto". Caso contrário, imprime "oi voce é menor de idade".
autor: eu
dia: hoje
versão: 1.0.0

"""

# alocação de memoria

idade = 0 

texto = ""

# entrada de dados

idade = int(input("\nQual é a sua idade?"))


# processamento de dados

if idade >= 18:
    texto = "Oi voce é um adulto"
elif idade > 13 and idade <= 17:
    texto = " oi voce é adolescente"
else :
    texto = "oi voce é criança"

# saída de dados

print(texto)

