# -*- coding: utf-8 -*-
# desafio1.py — Desafios da Fase 1.
# Imprimir as cidades que têm exatamente 1 estrada
# Imprimir as cidades com h(n) menor que 200km
# Descubra qual é a estrada mais longa do mapa.

from mapa import mapa_romenia, heuristica_bucareste

# ----- DESAFIO 1: cidades com exatamente 1 estrada -----
print('Desafio 1: cidades com exatamente 1 estrada')
for cidade in mapa_romenia:
    if len(mapa_romenia[cidade]) == 1:
        print(' ', cidade)

# ----- DESAFIO 2: cidades com h(n) menor que 200 km -----
print()
print('Desafio 2: cidades com h(n) menor que 200 km')
for cidade in heuristica_bucareste:
    if heuristica_bucareste[cidade] < 200:
        print(f'  {cidade:<15} h = {heuristica_bucareste[cidade]:>3} km')

# ----- DESAFIO 3: a estrada mais longa do mapa -----
print()
print('Desafio 3: estrada mais longa do mapa')
maior_custo = 0
maior_origem = ''
maior_destino = ''
for origem in mapa_romenia:
    for vizinho, custo in mapa_romenia[origem]:
        if custo > maior_custo:
            maior_custo = custo
            maior_origem = origem
            maior_destino = vizinho
print(f'  {maior_origem} -> {maior_destino} = {maior_custo} km')