# -*- coding: utf-8 -*-
# desafio4.py — Repetição de seis rodadas

from mapa import mapa_romenia, heuristica_bucareste

def expandir(no, explorados):

    f_atual, g_atual, cidade_atual, caminho_atual = no

    novos_nos = []

    for vizinho, custo in mapa_romenia[cidade_atual]:

        if vizinho in explorados:
            continue

        novo_g = g_atual + custo
        novo_f = novo_g + heuristica_bucareste[vizinho]
        novo_caminho = caminho_atual + [vizinho]

        novos_nos.append(
            (novo_f, novo_g, vizinho, novo_caminho)
        )

    return novos_nos


# Fronteira começa com Arad
fronteira = [
    (366, 0, 'Arad', ['Arad'])
]

explorados = set()

# Executa seis rodadas
for rodada in range(1, 7):

    fronteira.sort(key=lambda no: no[0])

    no = fronteira.pop(0)

    f, g, cidade, caminho = no

    explorados.add(cidade)

    print(f'Rodada {rodada}: expandindo {cidade} (f={f}, g={g})')

    fronteira = fronteira + expandir(no, explorados)

    print('Fronteira:')
    for f, g, cidade, caminho in fronteira:
        print(f'  {cidade} (f={f})')

    print('Explorados:', sorted(explorados))
    print()

print('Conclusão:')
print('O programa não para automaticamente ao encontrar Bucharest.')
print('Está faltando uma condição para verificar se a cidade atual é o objetivo.')