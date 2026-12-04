# -*- coding: utf-8 -*-
# desafio5.py — Comparação entre A* e busca gulosa

from mapa import mapa_romenia, heuristica_bucareste


def busca_gulosa(inicio, objetivo):

    fronteira = [
        (heuristica_bucareste[inicio], 0, inicio, [inicio])
    ]

    explorados = set()

    while fronteira:

        # Ordena somente pela heurística h
        fronteira.sort(key=lambda no: no[0])

        h, g, cidade, caminho = fronteira.pop(0)

        if cidade == objetivo:
            return caminho, g

        if cidade in explorados:
            continue

        explorados.add(cidade)

        for vizinho, custo in mapa_romenia[cidade]:

            if vizinho in explorados:
                continue

            novo_g = g + custo
            novo_h = heuristica_bucareste[vizinho]
            novo_caminho = caminho + [vizinho]

            fronteira.append(
                (novo_h, novo_g, vizinho, novo_caminho)
            )

    return None, float('inf')


def busca_com_teste_antecipado(inicio, objetivo):

    fronteira = [
        (heuristica_bucareste[inicio], 0, inicio, [inicio])
    ]

    explorados = set()

    while fronteira:

        fronteira.sort(key=lambda no: no[0] + no[1])

        f, g, cidade, caminho = fronteira.pop(0)

        if cidade in explorados:
            continue

        explorados.add(cidade)

        for vizinho, custo in mapa_romenia[cidade]:

            if vizinho in explorados:
                continue

            novo_g = g + custo

            # Testa o objetivo antes de terminar a expansão
            if vizinho == objetivo:
                return caminho + [vizinho], novo_g

            novo_f = novo_g + heuristica_bucareste[vizinho]

            fronteira.append(
                (novo_f, novo_g, vizinho, caminho + [vizinho])
            )

    return None, float('inf')


# Primeiro teste: busca gulosa
caminho, custo = busca_gulosa('Arad', 'Bucharest')

print('Busca gulosa:')
print('Caminho:', ' -> '.join(caminho))
print('Custo:', custo, 'km')

# Segundo teste: teste de objetivo antecipado
caminho, custo = busca_com_teste_antecipado('Arad', 'Bucharest')

print('\nBusca A* com teste de objetivo antecipado:')
print('Caminho:', ' -> '.join(caminho))
print('Custo:', custo, 'km')

print('\nConclusão:')
print('As duas alterações podem retornar um caminho de 450 km.')
print('O A* correto verifica o objetivo quando retira o nó da fronteira.')