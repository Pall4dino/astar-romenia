# -*- coding: utf-8 -*-
# desafio6.py — Desafios da Fase 6.
# Troque a heurística por zero: crie h_zero = {c: 0 for c in mapa_romenia} e passe-a para a busca.
# Rode a partir de Lugoj, Mehadia e Eforie e confira os custos no mapa da Figura 3.2.
# Conte quantas vezes o laço roda e imprima no resultado.

from mapa import mapa_romenia, heuristica_bucareste


def busca_a_estrela(inicio, objetivo, grafo, heuristica):
    """Busca A* em grafo. Devolve (caminho, custo, iteracoes)."""
    fronteira = [(heuristica[inicio], 0, inicio, [inicio])]
    explorados = set()
    iteracoes = 0

    while fronteira:
        iteracoes = iteracoes + 1
        fronteira.sort(key=lambda no: no[0])
        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)

        if cidade_atual == objetivo:
            return caminho, g_atual, iteracoes

        if cidade_atual in explorados:
            continue
        explorados.add(cidade_atual)

        for vizinho, custo_estrada in grafo.get(cidade_atual, []):
            if vizinho not in explorados:
                novo_g = g_atual + custo_estrada
                novo_f = novo_g + heuristica[vizinho]
                fronteira.append((novo_f, novo_g, vizinho, caminho + [vizinho]))

    return None, float('inf'), iteracoes


def mostrar(titulo, caminho, custo, iteracoes):
    print(titulo)
    print('  Caminho   :', ' -> '.join(caminho))
    print('  Custo     :', custo, 'km')
    print('  Iterações :', iteracoes)


# ----- REFERÊNCIA: A* normal de Arad até Bucharest -----
caminho, custo, iteracoes = busca_a_estrela('Arad', 'Bucharest',
                                            mapa_romenia, heuristica_bucareste)
mostrar('A* normal (Arad -> Bucharest)', caminho, custo, iteracoes)

# ----- DESAFIO 1: heurística zero -----
h_zero = {c: 0 for c in mapa_romenia}

print()
caminho, custo, iteracoes = busca_a_estrela('Arad', 'Bucharest',
                                            mapa_romenia, h_zero)
mostrar('Desafio 1: heurística zero (Arad -> Bucharest)', caminho, custo, iteracoes)

# ----- DESAFIO 2 e 3: outras origens, com a contagem de iterações -----
for origem in ['Lugoj', 'Mehadia', 'Eforie']:
    print()
    caminho, custo, iteracoes = busca_a_estrela(origem, 'Bucharest',
                                                mapa_romenia, heuristica_bucareste)
    mostrar(f'Desafio 2: {origem} -> Bucharest', caminho, custo, iteracoes)