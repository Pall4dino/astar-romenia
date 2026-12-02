# -*- coding: utf-8 -*-
# desafio3.py — Desafios da Fase 3.
# Copie o Passo 4 e expanda Sibiu à mão. Por que Arad apareceu?
# Ordene por no[1] (o g) em vez de no[0]. Que nó sai primeiro?

from mapa import mapa_romenia, heuristica_bucareste

# ----- PREPARAÇÃO: expandir Arad (Fase 3) -----
inicio = 'Arad'
no_inicial = (heuristica_bucareste[inicio], 0, inicio, [inicio])
fronteira = [no_inicial]

no = fronteira.pop(0)
f_atual, g_atual, cidade_atual, caminho = no

for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
    novo_g = g_atual + custo_estrada
    novo_h = heuristica_bucareste[vizinho]
    novo_f = novo_g + novo_h
    novo_caminho = caminho + [vizinho]
    fronteira.append((novo_f, novo_g, vizinho, novo_caminho))

# cópia da fronteira (depois de expandir Arad) para o desafio 2
fronteira_por_g = fronteira.copy()

# ----- DESAFIO 1: expandir Sibiu à mão -----
fronteira.sort(key=lambda no: no[0])
no = fronteira.pop(0)
f_atual, g_atual, cidade_atual, caminho = no

print('Desafio 1: expandindo', cidade_atual, f'(f = {f_atual})')

for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
    novo_g = g_atual + custo_estrada
    novo_h = heuristica_bucareste[vizinho]
    novo_f = novo_g + novo_h
    novo_caminho = caminho + [vizinho]
    fronteira.append((novo_f, novo_g, vizinho, novo_caminho))

fronteira.sort(key=lambda no: no[0])
print('Fronteira depois de expandir Sibiu, ordenada por f:')
for item in fronteira:
    print(' ', item)

# ----- DESAFIO 2: ordenar por g em vez de f -----
print()
print('Desafio 2: fronteira (depois de expandir Arad) ordenada por g')
fronteira_por_g.sort(key=lambda no: no[1])
for item in fronteira_por_g:
    print(' ', item)

primeiro = fronteira_por_g.pop(0)
print()
print('Primeiro nó a sair:', primeiro[2], f'com g = {primeiro[1]}')