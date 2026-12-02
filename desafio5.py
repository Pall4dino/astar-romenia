# -*- coding: utf-8 -*-
# desafio5.py — Desafios da Fase 5.
# Mude a ordenação para key=lambda no: heuristica_bucareste[no[2]] (só h).
# Depois desfaça.
# Mova o teste de objetivo para dentro do for, logo depois de calcular novo_g:
# if vizinho == objetivo: return caminho + [vizinho], novo_g
# Explique por quê com a árvore da Fase 6.

from mapa import mapa_romenia, heuristica_bucareste


def busca(inicio, objetivo, chave, testar_ao_gerar=False):
    """Busca em grafo com fronteira ordenada por 'chave'.

    chave: função que diz por qual valor do nó a fronteira é ordenada.
    testar_ao_gerar: se True, o teste de objetivo é feito ao GERAR o filho,
    e não ao retirar o nó da fronteira.
    """
    fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]
    explorados = set()

    while fronteira:
        fronteira.sort(key=chave)
        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)

        if cidade_atual == objetivo:
            return caminho, g_atual

        if cidade_atual in explorados:
            continue
        explorados.add(cidade_atual)

        for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
            if vizinho not in explorados:
                novo_g = g_atual + custo_estrada
                if testar_ao_gerar and vizinho == objetivo:
                    return caminho + [vizinho], novo_g
                novo_f = novo_g + heuristica_bucareste[vizinho]
                fronteira.append((novo_f, novo_g, vizinho, caminho + [vizinho]))

    return None, float('inf')


def ordem_por_f(no):
    return no[0]


def ordem_por_h(no):
    return heuristica_bucareste[no[2]]


def mostrar(titulo, caminho, custo):
    print(titulo)
    print('  Caminho:', ' -> '.join(caminho))
    print('  Custo  :', custo, 'km')


# ----- REFERÊNCIA: A* normal (ordena por f, testa ao retirar) -----
caminho, custo = busca('Arad', 'Bucharest', ordem_por_f)
mostrar('A* normal (ordenando por f)', caminho, custo)

# ----- DESAFIO 1: ordenar só pelo h (busca gulosa) -----
print()
caminho, custo = busca('Arad', 'Bucharest', ordem_por_h)
mostrar('Desafio 1: ordenando só por h (busca gulosa)', caminho, custo)

# ----- DESAFIO 2: teste de objetivo ao gerar o filho -----
print()
caminho, custo = busca('Arad', 'Bucharest', ordem_por_f, testar_ao_gerar=True)
mostrar('Desafio 2: teste de objetivo ao gerar o filho', caminho, custo)