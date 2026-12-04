# -*- coding: utf-8 -*-
# desafio2.py — Custo de um caminho alternativo

from fase2_caminhos import custo_do_caminho, mostrar_g_h_f

# Caminho alternativo de Arad até Bucharest
caminho = [
    'Arad',
    'Timisoara',
    'Lugoj',
    'Mehadia',
    'Drobeta',
    'Craiova',
    'Pitesti',
    'Bucharest'
]

# Calcula o custo total do caminho
custo = custo_do_caminho(caminho)

print('Caminho alternativo:')
print(' -> '.join(caminho))

print('Custo total:', custo, 'km')

# Mostra os valores de g, h e f
print('\nValores de g, h e f:')
mostrar_g_h_f(caminho)

print('\nConclusão:')
print('O caminho alternativo custa', custo, 'km.')
print('O valor de f ultrapassa 418 km em Timisoara.')