"""
Promaga soma_estruturado
Descriçao: este programa le dois numeros do teclado, calcula a soma e coloca o resultado na tela.
autor: eu
data: 24/03/2026
versão: 0.0.01
"""

# alocação de memoria

parcela = 0

soma = 0 

num = 0

# entrada de dados

while parcela < 2:
    num = int(input(f'informe a parcela {parcela + 1}')) #entrada
    soma = soma + num # processamento com acumulador
    parcela = parcela + 1 # contador de parcelas

# processamento de dados

# saída de dados

print(f'A soma dos numeros e igual a:', soma)

