# astar-romenia

Busca A\* em Python: o caminho mais barato de **Arad** até **Bucareste** no mapa rodoviário da Romênia (Russell & Norvig, cap. 3), construída em 6 fases na disciplina de Engenharia de Software.

**Aluno:** Pablo Yuri Ventura Palladino

**Curso:** Análise e Desenvolvimento de Sistemas (ADS), Fatec Araraquara

**Disciplina:** Engenharia de Software

---

## Resultado

```
Arad -> Sibiu -> Rimnicu Vilcea -> Pitesti -> Bucharest
418 km em 4 passos (igual à Figura 3.24 do livro)
```

O caminho por Fagaras tem menos cidades, mas custa 450 km. É o que a busca gulosa devolve, e o A\* o descarta porque seu `f` é maior que o do caminho por Pitesti.

## Como rodar

Requisitos: **Python 3**. Não há bibliotecas externas.

```bash
git clone https://github.com/Pall4dino/astar-romenia.git
cd astar-romenia
python a_estrela.py
```

No Windows, se `python` não for reconhecido, use `py a_estrela.py`.

A saída termina com a conferência automática:

```
Conferido: igual ao livro (418 km, 4 passos).
```

## Como o A\* funciona

A cada rodada, o algoritmo retira da **fronteira** (lista de opções ainda não exploradas) o nó de menor `f`:

```
f(n) = g(n) + h(n)
```

| Símbolo | Nome | Significado no mapa |
|---|---|---|
| `g(n)` | custo do caminho | km já percorridos de Arad até `n`, somando as estradas reais |
| `h(n)` | heurística | km em linha reta de `n` até Bucareste (estimativa) |
| `f(n)` | custo estimado total | quanto custaria a viagem inteira passando por `n` |

Pontos importantes da implementação:

- Cada nó é uma tupla `(f, g, cidade, caminho)`, com o `f` na posição 0 para ordenar a fronteira por ele.
- Um conjunto de **explorados** impede que a busca volte a cidades já expandidas.
- O **teste de objetivo é feito ao retirar o nó** da fronteira, não ao gerá-lo. Por isso o nó de Bucharest com 418 km sai antes do de 450 km.

### Rastro da execução

| # | Expande | g | h | f |
|---|---|---|---|---|
| 1 | Arad | 0 | 366 | 366 |
| 2 | Sibiu | 140 | 253 | 393 |
| 3 | Rimnicu Vilcea | 220 | 193 | 413 |
| 4 | Fagaras | 239 | 176 | 415 |
| 5 | Pitesti | 317 | 100 | 417 |
| 6 | Bucharest | 418 | 0 | 418 |

### Outras origens (até Bucareste)

| Origem | Custo | Caminho |
|---|---|---|
| Timisoara | 536 km | Timisoara -> Arad -> Sibiu -> Rimnicu Vilcea -> Pitesti -> Bucharest |
| Oradea | 429 km | Oradea -> Sibiu -> Rimnicu Vilcea -> Pitesti -> Bucharest |
| Craiova | 239 km | Craiova -> Pitesti -> Bucharest |
| Iasi | 319 km | Iasi -> Vaslui -> Urziceni -> Bucharest |

## Fases do projeto

Cada fase é um arquivo novo que importa os dados de `mapa.py` e termina com um commit.

| Fase | Assunto | Arquivo |
|---|---|---|
| 0 | Ambiente, Git e GitHub | `README.md` |
| 1 | Navegar nos dados (dicionários, listas e tuplas) | `mapa.py`, `fase1_explorar.py` |
| 2 | Funções, custo de caminho e `f = g + h` | `fase2_caminhos.py` |
| 3 | O nó e a fronteira, à mão | `fase3_fronteira.py` |
| 4 | Função `expandir` e conjunto de explorados | `fase4_expandir.py` |
| 5 | O laço `while` da busca A\* | `fase5_busca.py` |
| 6 | Programa completo com `main()` | `a_estrela.py` |

## Desafios

| Arquivo | Desafios | Resposta |
|---|---|---|
| `desafio1.py` | Cidades com 1 estrada; cidades com h < 200 km; estrada mais longa | Giurgiu, Eforie e Neamt; 10 cidades com h < 200; Fagaras–Bucharest (211 km) |
| `desafio2.py` | Custo do caminho por Timisoara; cidade em que f passa de 418 | 733 km; Timisoara (f = 447) |
| `desafio3.py` | Expandir Sibiu à mão; ordenar a fronteira por g | Arad reaparece (ainda não há explorados); sai Zerind (g = 75) |
| `desafio4.py` | Seis rodadas em vez de três | Falta o teste de objetivo e um `while` que pare ao chegar |
| `desafio5.py` | Busca gulosa (só h); teste de objetivo ao gerar | Os dois devolvem 450 km, pois chegam a Bucharest por Fagaras |
| `desafio6.py` | Heurística zero; outras origens; contagem de iterações | Continua 418 km, mas as iterações sobem de 6 para 14 |

Para rodar qualquer um: `python desafioN.py` (troque `N` pelo número da fase).

## Estrutura do repositório

```
astar-romenia/
├── mapa.py              # dados: mapa_romenia e heuristica_bucareste
├── fase1_explorar.py
├── fase2_caminhos.py
├── fase3_fronteira.py
├── fase4_expandir.py
├── fase5_busca.py
├── a_estrela.py         # programa final (Fase 6)
├── desafio1.py ... desafio6.py
├── .gitignore
└── README.md
```

## Referência

RUSSELL, S.; NORVIG, P. *Inteligência Artificial*. 3. ed. Rio de Janeiro: Elsevier, 2013. Capítulo 3: Resolução de problemas por meio de busca (seções 3.1, 3.3 e 3.5.2; Figuras 3.2, 3.22 e 3.24).
