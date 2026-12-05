# -*- coding: utf-8 -*-
# desafio3.py — Expansão manual de Sibiu

from mapa import mapa_romenia, heuristica_bucareste

# Cada nó possui: (f, g, cidade, caminho)

# Fronteira inicial após expandir Arad
fronteira = [
    (449, 75, 'Zerind', ['Arad', 'Zerind']),
    (393, 140, 'Sibiu', ['Arad', 'Sibiu']),
    (447, 118, 'Timisoara', ['Arad', 'Timisoara'])
]

print('Fronteira inicial:')
for no in fronteira:
    print(no)

# Ordena pelo menor f e retira Sibiu
fronteira.sort(key=lambda no: no[0])
no = fronteira.pop(0)

f_atual, g_atual, cidade_atual, caminho_atual = no

print('\nCidade expandida:', cidade_atual)

# Expande os vizinhos de Sibiu
for vizinho, custo in mapa_romenia[cidade_atual]:

    novo_g = g_atual + custo
    novo_f = novo_g + heuristica_bucareste[vizinho]
    novo_caminho = caminho_atual + [vizinho]

    fronteira.append(
        (novo_f, novo_g, vizinho, novo_caminho)
    )

# Ordena a fronteira pelo menor f
fronteira.sort(key=lambda no: no[0])

print('\nFronteira ordenada pelo f:')
for f, g, cidade, caminho in fronteira:
    print(f'{cidade}: f={f}, g={g}')

# Agora ordena pelo custo real g
fronteira.sort(key=lambda no: no[1])

print('\nFronteira ordenada pelo g:')
for f, g, cidade, caminho in fronteira:
    print(f'{cidade}: g={g}, f={f}')

print('\nPrimeiro nó pela ordenação de g:')
print(fronteira[0][2])

print('\nConclusão:')
print('Ordenar por g representa a busca de custo uniforme.')
print('Arad reaparece porque ainda não estamos evitando cidades exploradas.')
git diff -- README.md
