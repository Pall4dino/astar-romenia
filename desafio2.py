# -*- coding: utf-8 -*-
# desafio2.py — Desafios da Fase 2.
# Calcule o custo de Arad → Timisoara → Lugoj → Mehadia → Drobeta → Craiova → Pitesti → Bucharest.
# Chame mostrar_g_h_f para esse caminho. Em que cidade o f passa de 418?

from mapa import mapa_romenia, heuristica_bucareste


def custo_da_estrada(origem, destino):
    """Devolve os km da estrada origem -> destino, ou None se ela não existe."""
    for vizinho, custo in mapa_romenia[origem]:
        if vizinho == destino:
            return custo
    return None


def custo_do_caminho(caminho):
    """Recebe uma lista de cidades e devolve a soma das estradas, em km."""
    total = 0
    for i in range(len(caminho) - 1):
        total = total + custo_da_estrada(caminho[i], caminho[i + 1])
    return total


def mostrar_g_h_f(caminho):
    """Para cada cidade do caminho imprime g (já andado), h (falta) e f = g + h."""
    print(f'  {"cidade":<15} {"g(n)":>5} {"h(n)":>5} {"f(n)":>5}')
    for i in range(len(caminho)):
        cidade = caminho[i]
        g = custo_do_caminho(caminho[:i + 1])
        h = heuristica_bucareste[cidade]
        f = g + h
        print(f'  {cidade:<15} {g:>5} {h:>5} {f:>5}')


caminho_longo = ['Arad', 'Timisoara', 'Lugoj', 'Mehadia', 'Drobeta',
                 'Craiova', 'Pitesti', 'Bucharest']

# ----- DESAFIO 1: custo do caminho por Timisoara -----
print('Desafio 1: custo do caminho por Timisoara')
print('  Caminho:', ' -> '.join(caminho_longo))
print('  custo =', custo_do_caminho(caminho_longo), 'km')

# ----- DESAFIO 2: valores g, h, f e a cidade onde f passa de 418 -----
print()
print('Desafio 2: valores de g, h e f ao longo desse caminho')
mostrar_g_h_f(caminho_longo)

for i in range(len(caminho_longo)):
    cidade = caminho_longo[i]
    f = custo_do_caminho(caminho_longo[:i + 1]) + heuristica_bucareste[cidade]
    if f > 418:
        print()
        print(f'  Primeira cidade com f acima de 418: {cidade} (f = {f})')
        break