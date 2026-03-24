"""

programa adulto

Este programa pergunta a idade de uma pessoa. Se a pessoa for maior de 18 anos, po programa imprime na tela "oi voce é um adulto"
autor: eu
dia: hoje
versão: 0.0.1

"""

# alocação de memoria

idade = 0 

texto = ""

# entrada de dados

idade = int(input("\nQual é a sua idade?"))

# processamento de dados

if idade >= 18:
    texto = "Oi voce é um adulto"


# saída de dados

print(texto)

