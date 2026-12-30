# Module 03: Data Quest

**Aprendes:** listas, tuplos, sets, dicionários, geradores, compreensões.

**Regras**
- Type hints em tudo, e `mypy` sem erros.
- O programa nunca rebenta: trata os erros com `try` / `except`.
- **Proibido usar ficheiros.** Os dados vêm dos argumentos, do teclado ou do
  próprio código.
- `str`, `int`, `float` e os seus métodos (`split`, `strip`, `capitalize`...)
  são sempre permitidos.
- Cada estrutura nova, e os seus métodos, pode usar-se a partir do exercício
  que a apresenta.
- Os textos podem ser diferentes dos exemplos.

É o módulo mais importante: vai com calma.

| Estrutura | Escreve-se | Serve para |
| --- | --- | --- |
| lista | `[1, 2, 2]` | ordem, pode mudar |
| tuplo | `(1, 2)` | ordem, não muda |
| set | `{1, 2}` | valores únicos, sem ordem |
| dicionário | `{"a": 1}` | chave → valor |

---

## Ex. 0: `ex0/ft_command_quest.py`
**Autorizado:** `import sys`, `sys.argv`, `len()`, `print()`

`sys.argv` é a lista dos argumentos, como o `argv` de C: `sys.argv[0]` é o nome
do programa. Mostra:
1. O nome do programa.
2. Quantos argumentos recebeu e cada um, numerado a partir de 1. Se não houver
   nenhum, `No arguments provided!`.
3. O total, que é o `len(sys.argv)` e por isso inclui o nome do programa.
```
$ python3 ft_command_quest.py
=== Command Quest ===
Program name: ft_command_quest.py
No arguments provided!
Total arguments: 1

$ python3 ft_command_quest.py hello world 42
=== Command Quest ===
Program name: ft_command_quest.py
Arguments received: 3
Argument 1: hello
Argument 2: world
Argument 3: 42
Total arguments: 4
```
Testa também com aspas: `"Data Quest"` é **um** argumento.

## Ex. 1: `ex1/ft_score_analytics.py`
**Autorizado:** `import sys`, `sys.argv`, `len()`, `sum()`, `max()`, `min()`,
`print()`

Recebe pontuações nos argumentos:
1. Converte cada uma para `int` e guarda-a numa **lista**.
2. Se um argumento não for um número, avisa e continua com os outros.
3. Se não sobrar nenhuma pontuação (ou não houver argumentos), mostra como se
   usa o programa.
4. Senão, mostra: lista, quantidade, total, média, máximo, mínimo e a diferença
   entre máximo e mínimo.
```
$ python3 ft_score_analytics.py 1500 2300 1800 2100 1950
=== Player Score Analytics ===
Scores processed: [1500, 2300, 1800, 2100, 1950]
Total players: 5
Total score: 9650
Average score: 1930.0
High score: 2300
Low score: 1500
Score range: 800

$ python3 ft_score_analytics.py ab ac
=== Player Score Analytics ===
Invalid parameter: 'ab'
Invalid parameter: 'ac'
No scores provided. Usage: python3 ft_score_analytics.py <score1> <score2> ...
```

## Ex. 2: `ex2/ft_coordinate_system.py`
**Autorizado:** `import math`, `math.sqrt()`, `input()`, `round()`, `print()`

`get_player_pos() -> tuple[float, float, float]`
1. Pede coordenadas no formato `x,y,z` (aceita espaços à volta das vírgulas).
2. Se não forem três valores, mostra `Invalid syntax`; se um não for número,
   diz qual. Nos dois casos **volta a perguntar**.
3. Quando estiver tudo certo, devolve um **tuplo** de três `float`.

**O programa:**
1. Pede um ponto; mostra o tuplo e cada coordenada separada.
2. Mostra a distância desse ponto ao centro `(0, 0, 0)`.
3. Pede outro ponto e mostra a distância entre os dois.

```
distância = sqrt((x2-x1)² + (y2-y1)² + (z2-z1)²)     arredonda a 4 casas
```
```
=== Game Coordinate System ===
Get a first set of coordinates
Enter new coordinates as floats in format 'x,y,z': hello world
Invalid syntax
Enter new coordinates as floats in format 'x,y,z': 1.0 , 2.5, 3.0
Got a first tuple: (1.0, 2.5, 3.0)
It includes: X=1.0, Y=2.5, Z=3.0
Distance to center: 4.0311
Get a second set of coordinates
Enter new coordinates as floats in format 'x,y,z': 4,abc,5
Error on parameter 'abc': could not convert string to float: 'abc'
Enter new coordinates as floats in format 'x,y,z': 4,5,6
Distance between the 2 sets of coordinates: 4.9244
```

## Ex. 3: `ex3/ft_achievement_tracker.py`
**Autorizado:** `len()`, `print()`, `import random`, `random.*`, `set()`,
`set.union()`, `set.intersection()`, `set.difference()`

`gen_player_achievements() -> set[str]`: a partir de uma lista fixa de
conquistas (umas 14), escolhe à sorte **quantas** e **quais** o jogador tem, e
devolve-as num **set**.

**O programa**, com pelo menos **4 jogadores**, mostra:

| O quê | Quer dizer | Operação |
| --- | --- | --- |
| As de cada jogador | o set dele | |
| Todas as diferentes | as que pelo menos um tem | união |
| Comuns | as que **todos** têm | interseção |
| `Only Alice has` | as que mais ninguém tem | diferença para a união dos outros |
| `Alice is missing` | as da lista **completa** que lhe faltam | diferença |

```
=== Achievement Tracker System ===
Player Alice: {'Boss Slayer', 'Speed Runner', 'Survivor'}
Player Bob: {'Speed Runner', 'Strategist'}
...
All distinct achievements: {'Boss Slayer', 'Speed Runner', ...}
Common achievements: {'Speed Runner'}
Only Alice has: {'Boss Slayer'}
Only Bob has: set()
...
Alice is missing: {'Strategist', 'Treasure Hunter', ...}
```
Ajusta os números para que os resultados não saiam quase sempre vazios.
**Sabe explicar:** porque é que um set vazio aparece como `set()` e não `{}`.

## Ex. 4: `ex4/ft_inventory_system.py`
**Autorizado:** `import sys`, `sys.argv`, `len()`, `print()`, `sum()`,
`list()`, `round()`, `dict.keys()`, `dict.values()`, `dict.update()`

Lê argumentos `item:quantidade` para um **dicionário**, com a quantidade em
`int`. Rejeita, com um aviso, os que:
- não têm o formato certo (`hello`);
- têm uma quantidade que não é número (`key:value`);
- repetem um item: fica o **primeiro** (`sword:2`).

Depois mostra, por esta ordem: o inventário, a lista dos itens, a quantidade
total, a percentagem de cada item (1 casa), o que há em maior e em menor
quantidade (em empate, o primeiro). No fim, junta um item novo com `update()` e
mostra o inventário outra vez.
```
$ python3 ft_inventory_system.py sword:1 potion:5 shield:2 armor:3 helmet:1 sword:2 hello key:value
=== Inventory System Analysis ===
Redundant item 'sword' - discarding
Error - invalid parameter 'hello'
Quantity error for 'key': invalid literal for int() with base 10: 'value'
Got inventory: {'sword': 1, 'potion': 5, 'shield': 2, 'armor': 3, 'helmet': 1}
Item list: ['sword', 'potion', 'shield', 'armor', 'helmet']
Total quantity of the 5 items: 12
Item sword represents 8.3%
Item potion represents 41.7%
Item shield represents 16.7%
Item armor represents 25.0%
Item helmet represents 8.3%
Item most abundant: potion with quantity 5
Item least abundant: sword with quantity 1
Updated inventory: {'sword': 1, 'potion': 5, 'shield': 2, 'armor': 3, 'helmet': 1, 'magic_item': 1}
```
**Atenção:** testa sem argumentos. Com o inventário vazio não podes dividir
pelo total.

## Ex. 5: `ex5/ft_data_stream.py`
**Autorizado:** `next()`, `range()`, `len()`, `print()`, `import typing`,
`typing.Generator`, `import random`, `random.*`

Um **gerador** é uma função com `yield`: entrega um valor, fica em pausa, e
continua dali quando lhe pedem o seguinte.
```python
def contar() -> typing.Generator[int, None, None]:
    n = 0
    while True:
        yield n
        n += 1
```

Cria dois:

| Gerador | Faz |
| --- | --- |
| `gen_event()` | não acaba nunca. Entrega tuplos `(jogador, ação)` à sorte, a partir de duas listas tuas |
| `consume_event(events)` | recebe uma lista, tira de lá um elemento à sorte e entrega-o, até a lista ficar vazia |

**O programa:**
1. Mostra **1000** eventos de `gen_event()`, pedidos um a um com `next()`.
2. Cria uma lista com mais **10** eventos e mostra-a.
3. Percorre `consume_event(lista)` com `for ... in`, mostrando o evento tirado
   e o que resta.
```
=== Game Data Stream Processor ===
Event 0: Player bob did action run
...
Event 999: Player alice did action move
Built list of 10 events: [('charlie', 'move'), ('dylan', 'grab'), ...]
Got event from list: ('dylan', 'grab')
Remains in list: [('charlie', 'move'), ...]
...
Remains in list: []
```

## Ex. 6: `ex6/ft_data_alchemist.py`
**Autorizado:** `import random`, `random.*`, `print()`, `len()`, `sum()`,
`round()`

Uma **compreensão** cria uma coleção numa linha:
```python
pares = [n * 2 for n in numeros if n > 0]
tamanhos = {p: len(p) for p in palavras}
```

Parte de uma lista de nomes, uns com maiúscula e outros sem, e cria **com
compreensões**:

| Resultado | Tipo | Conteúdo |
| --- | --- | --- |
| 1 | lista | todos os nomes, com maiúscula |
| 2 | lista | só os que **já** tinham maiúscula |
| 3 | dicionário | cada nome da lista 1 → pontuação à sorte |
| 4 | dicionário | os do 3 com pontuação **acima da média** |

Mostra a lista inicial, os quatro resultados e a média (2 casas).
```
=== Game Data Alchemist ===
Initial list of players: ['Alice', 'bob', 'Charlie', 'dylan']
New list with all names capitalized: ['Alice', 'Bob', 'Charlie', 'Dylan']
New list of capitalized names only: ['Alice', 'Charlie']
Score dict: {'Alice': 263, 'Bob': 666, 'Charlie': 907, 'Dylan': 170}
Score average is 501.5
High scores: {'Bob': 666, 'Charlie': 907}
```
Cada compreensão fica numa só linha, se couber em 79 caracteres.
