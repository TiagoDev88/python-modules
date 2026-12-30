# Module 01: Code Cultivation

**Aprendes:** classes, `__init__`, encapsulamento, herança, métodos de classe.

**Regras**
- Type hints em todas as funções e métodos, e `mypy` sem erros.
- Cada ficheiro é um programa: as classes em cima e os testes no fim, dentro de
  `if __name__ == "__main__":`. Tem de correr sem erros.
- Classes em `PascalCase`; funções e variáveis em `snake_case`.
- Os textos podem ser diferentes dos exemplos; a informação tem de lá estar.
- Só validas dados quando o exercício o pede.
- `str.capitalize()` é sempre permitido.
- **Cada exercício parte do anterior:** copia a classe para o ficheiro novo e
  melhora-a.

**Vens de C++:** `self` é o `this`, mas escreve-se sempre. `__init__` faz de
construtor. Não há `private`: `_height` é um aviso entre programadores.

---

## Ex. 0: `ex0/ft_garden_intro.py`
**Autorizado:** `print()`

Um programa sem classes nem funções tuas:
1. Usa `if __name__ == "__main__":`.
2. Guarda em três variáveis o nome, a altura e a idade de uma planta.
3. Mostra-as com `print()`.
```
$ python3 ft_garden_intro.py
=== Welcome to My Garden ===
Plant: Rose
Height: 25cm
Age: 30 days
=== End of Program ===
```
**Sabe explicar:** para que serve o `if __name__`, e o que faz a linha `#!`
(shebang) no início de um ficheiro.

## Ex. 1: `ex1/ft_garden_data.py`
**Autorizado:** `print()`

1. Cria a classe `Plant` com três atributos: nome (`str`), altura em cm e idade
   em dias (`int`).
2. Cria o método `show()`, que mostra a planta numa linha.
3. No teste, cria **pelo menos 3** plantas diferentes e chama `show()` em cada.

Aqui podes criar a planta e preencher os atributos depois, ou usar já o
`__init__` (que só é pedido no ex. 3).
```
=== Garden Plant Registry ===
Rose: 25cm, 30 days old
Sunflower: 80cm, 45 days old
Cactus: 15cm, 120 days old
```

## Ex. 2: `ex2/ft_plant_growth.py`
**Autorizado:** `print()`, `range()`, `round()`

Junta dois métodos à `Plant`:

| Método | Faz |
| --- | --- |
| `grow()` | aumenta a altura |
| `age()` | aumenta a idade |

Tu decides como: com parâmetros (`grow(0.8)`) ou com um atributo que diz quanto
a planta cresce por dia. Plantas diferentes devem poder crescer a ritmos
diferentes. A altura passa a ser `float`.

**No teste:** mostra a planta no início, simula **7 dias** (em cada um cresce,
envelhece 1 dia e é mostrada) e no fim mostra quanto cresceu na semana
(altura final menos a inicial).
```
=== Garden Plant Growth ===
Rose: 25.0cm, 30 days old
=== Day 1 ===
Rose: 25.8cm, 31 days old
...
=== Day 7 ===
Rose: 30.6cm, 37 days old
Growth this week: 5.6cm
```
**Atenção:** um método e um atributo não podem ter o mesmo nome. Se o método é
`age()`, dá outro nome ao atributo da idade. Usa `round(x, 1)` para não
aparecerem números como `30.600000000000005`.

## Ex. 3: `ex3/ft_plant_factory.py`
**Autorizado:** `print()`, `range()`, `round()`

As plantas passam a ser criadas já completas: `Plant("Rose", 25.0, 30)`. É o
`__init__` que recebe o nome, a altura e a idade iniciais.

**No teste:** cria **pelo menos 5** plantas diferentes e mostra-as todas. O
`show()` do exercício anterior serve sem mudanças.
```
=== Plant Factory Output ===
Created: Rose: 25.0cm, 30 days old
Created: Oak: 200.0cm, 365 days old
Created: Cactus: 5.0cm, 90 days old
Created: Sunflower: 80.0cm, 45 days old
Created: Fern: 15.0cm, 120 days old
```

## Ex. 4: `ex4/ft_garden_security.py`
**Autorizado:** `print()`, `range()`, `round()`

Impede que a altura e a idade fiquem com valores negativos.

1. Os atributos passam a ter **um** `_` no início (`_height`), e não dois.
2. Cria os métodos:

| Método | Faz |
| --- | --- |
| `get_height()`, `get_age()` | devolvem o valor |
| `set_height(valor)`, `set_age(valor)` | mudam o valor, se não for negativo |

3. Com um valor negativo, o `set_...` mostra uma mensagem de erro e **deixa
   tudo como estava**.
4. Criar uma planta com valores negativos também mostra o erro, e a planta fica
   com um valor por omissão (por exemplo, 0).

**No teste:** cria uma planta, muda a altura e a idade para valores válidos,
tenta valores negativos nos dois e mostra o estado final.
```
=== Garden Security System ===
Plant created: Rose: 15.0cm, 10 days old
Height updated: 25cm
Age updated: 30 days
Rose: Error, height can't be negative
Height update rejected
Rose: Error, age can't be negative
Age update rejected
Current state: Rose: 25.0cm, 30 days old
```

## Ex. 5: `ex5/ft_plant_types.py`
**Autorizado:** `super()`, `print()`, `range()`, `round()`

Cria três classes que herdam de `Plant`:

| Classe | Atributos novos | Comportamento novo |
| --- | --- | --- |
| `Flower` | `color` (`str`) | `bloom()`: passa a estar florida |
| `Tree` | `trunk_diameter` (`float`) | `produce_shade()`: mostra a sombra que faz |
| `Vegetable` | `harvest_season` (`str`), `nutritional_value` (`int`) | o valor nutricional começa em 0 e sobe quando se chama `grow()` e `age()` |

- O `__init__` de cada uma chama o de `Plant` com `super().__init__(...)`.
- O `show()` de cada uma mostra a linha normal, com `super().show()`, e depois
  os dados próprios. O da `Flower` diz também se já floriu.
- Não repitas código que já está em `Plant`, nem valides os atributos novos.

**No teste:** cria uma de cada. Mostra a flor antes e depois de `bloom()`, pede
sombra à árvore, e mostra o legume antes e depois de crescer e envelhecer.
```
=== Flower
Rose: 15.0cm, 10 days old
 Color: red
 Rose has not bloomed yet
[asking the rose to bloom]
Rose: 15.0cm, 10 days old
 Color: red
 Rose is blooming beautifully!
=== Tree
Oak: 200.0cm, 365 days old
 Trunk diameter: 5.0cm
[asking the oak to produce shade]
Tree Oak now produces a shade of 200.0cm long and 5.0cm wide.
=== Vegetable
Tomato: 5.0cm, 10 days old
 Harvest season: April
 Nutritional value: 0
[make tomato grow and age for 20 days]
Tomato: 47.0cm, 30 days old
 Harvest season: April
 Nutritional value: 20
```
No exemplo, o tomate cresce 2.1cm e ganha 1 de valor nutricional por dia. Podes
escolher outros números.

## Ex. 6: `ex6/ft_garden_analytics.py`
**Autorizado:** `super()`, `print()`, `range()`, `round()`, `staticmethod()`,
`classmethod()` (ou `@staticmethod` e `@classmethod`)

Parte do ex. 5 e junta, por esta ordem:

1. **Método estático em `Plant`:** recebe uma idade em dias e devolve `True` se
   for mais de um ano (365 dias).
2. **Método de classe em `Plant`:** cria e devolve uma planta "anónima", para
   quando ainda não há dados: `Unknown plant`, 0.0cm, 0 dias.
3. **Classe `Seed`, que herda de `Flower`:** tem o número de sementes. É 0 até
   florir; depois de `bloom()`, passa a ter o número definido. O `show()`
   mostra também as sementes.
4. **Estatísticas:** uma classe definida **dentro** de `Plant`. Cada planta tem
   a sua, num atributo com `_`. Conta as chamadas a `grow()`, `age()` e
   `show()`, e tem um método que as mostra.
5. **`Tree`** conta também as chamadas a `produce_shade()`.
6. **Uma função fora das classes** que recebe qualquer planta e mostra as suas
   estatísticas. É a mesma para todos os tipos.

**No teste:** experimenta as idades 30 e 400, uma `Flower`, uma `Tree`, uma
`Seed` e uma planta anónima, com as estatísticas de cada uma.
```
=== Check year-old
Is 30 days more than a year? -> False
Is 400 days more than a year? -> True
=== Flower
Rose: 15.0cm, 10 days old
 Color: red
 Rose has not bloomed yet
Stats: 0 grow, 0 age, 1 show
[asking the rose to grow and bloom]
Rose: 23.0cm, 10 days old
 Color: red
 Rose is blooming beautifully!
Stats: 1 grow, 0 age, 2 show
=== Tree
Oak: 200.0cm, 365 days old
 Trunk diameter: 5.0cm
Stats: 0 grow, 0 age, 1 show
 0 shade
[asking the oak to produce shade]
Tree Oak now produces a shade of 200.0cm long and 5.0cm wide.
Stats: 0 grow, 0 age, 1 show
 1 shade
=== Seed
Sunflower: 80.0cm, 45 days old
 Color: yellow
 Sunflower has not bloomed yet
 Seeds: 0
[make sunflower grow, age and bloom]
Sunflower: 110.0cm, 65 days old
 Color: yellow
 Sunflower is blooming beautifully!
 Seeds: 42
Stats: 1 grow, 1 age, 2 show
=== Anonymous
Unknown plant: 0.0cm, 0 days old
Stats: 0 grow, 0 age, 1 show
```
**Atenção:** `show()` conta **uma** vez, mesmo quando uma subclasse chama
`super().show()`. No exemplo, `grow()` e `age()` recebem quanto aumentar.
