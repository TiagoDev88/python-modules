# Module 07: DataDeck

**Aprendes:** abstract factory, capacidades por herança múltipla, strategy.

**Regras**
- Type hints em tudo, e `mypy` sem erros.
- Só podes importar `typing`, `abc` e o teu código. Sem bibliotecas externas,
  `eval()` ou `exec()`.
- O programa nunca rebenta: trata os erros.
- Cada `exN/` é um **pacote**: tem `__init__.py` e os ficheiros que quiseres.
- O `__init__.py` expõe **só as fábricas** (e, no ex. 2, as estratégias). Quem
  usa o pacote nunca cria uma criatura diretamente.
- Os programas de teste ficam em `module-07/`, fora das pastas `exN/`, e correm
  a partir daí: `python3 battle.py`.
- Os métodos **devolvem** texto; quem mostra são os programas de teste.

Precisas de herança e classes abstratas (01 e 05) e de imports (06).

---

## Ex. 0: `ex0/` e `battle.py` (Abstract Factory)
Uma **fábrica** cria objetos da mesma família, sem que quem a usa saiba que
classes são.

**Em `ex0/`:**

`Creature`, abstrata, com o nome e o tipo como atributos:

| Método | |
| --- | --- |
| `attack() -> str` | abstrato |
| `describe() -> str` | já escrito aqui: `Flameling is a Fire type Creature` |

`CreatureFactory`, abstrata, com dois métodos abstratos que devolvem uma
`Creature`: `create_base()` e `create_evolved()`.

| Fábrica | | Criatura | Tipo | `attack()` devolve |
| --- | --- | --- | --- | --- |
| `FlameFactory` | base | `Flameling` | Fire | `Flameling uses Ember!` |
| | evoluída | `Pyrodon` | Fire/Flying | `Pyrodon uses Flamethrower!` |
| `AquaFactory` | base | `Aquabub` | Water | `Aquabub uses Water Gun!` |
| | evoluída | `Torragon` | Water | `Torragon uses Hydro Pump!` |

**Em `battle.py`:**
1. Uma função que recebe **uma** fábrica, cria a base e a evoluída, e faz cada
   uma descrever-se e atacar. Chama-a com as duas fábricas.
2. Outra que recebe **duas** fábricas e põe as criaturas base a lutar.
```
Testing factory
Flameling is a Fire type Creature
Flameling uses Ember!
Pyrodon is a Fire/Flying type Creature
Pyrodon uses Flamethrower!

Testing factory
Aquabub is a Water type Creature
Aquabub uses Water Gun!
Torragon is a Water type Creature
Torragon uses Hydro Pump!

Testing battle
Flameling is a Fire type Creature
 vs.
Aquabub is a Water type Creature
 fight!
Flameling uses Ember!
Aquabub uses Water Gun!
```

## Ex. 1: `ex1/` e `capacitor.py` (Capacidades)
Usa as classes do `ex0`. Uma capacidade é uma classe abstrata **à parte**, que
não herda de `Creature`:

| Classe | Métodos abstratos (devolvem texto) |
| --- | --- |
| `HealCapability` | `heal()` |
| `TransformCapability` | `transform()` e `revert()` |

A `TransformCapability` guarda num atributo se a criatura está transformada. O
`attack()` dessas criaturas muda conforme esse estado.

As criaturas novas herdam de `Creature` **e** de uma capacidade. As fábricas
herdam de `CreatureFactory`.

**`HealingCreatureFactory`**

| | `Sproutling` (base, Grass) | `Bloomelle` (evoluída, Grass/Fairy) |
| --- | --- | --- |
| `attack()` | `... uses Vine Whip!` | `... uses Petal Dance!` |
| `heal()` | `... heals itself for a small amount` | `... heals itself and others for a large amount` |

**`TransformCreatureFactory`**

| | `Shiftling` (base, Normal) | `Morphagon` (evoluída, Normal/Dragon) |
| --- | --- | --- |
| `attack()` normal | `... attacks normally.` | `... attacks normally.` |
| `transform()` | `... shifts into a sharper form!` | `... morphs into a dragonic battle form!` |
| `attack()` transformada | `... performs a boosted strike!` | `... unleashes a devastating morph strike!` |
| `revert()` | `... returns to normal.` | `... stabilizes its form.` |

**Em `capacitor.py`,** para a base e para a evoluída:
- as que curam: descreve, ataca, cura;
- as que se transformam: descreve, ataca, transforma, ataca outra vez, reverte.
```
Testing Creature with healing capability
 base:
Sproutling is a Grass type Creature
Sproutling uses Vine Whip!
Sproutling heals itself for a small amount
...
Testing Creature with transform capability
 base:
Shiftling is a Normal type Creature
Shiftling attacks normally.
Shiftling shifts into a sharper form!
Shiftling performs a boosted strike!
Shiftling returns to normal.
```
**Pista:** `create_base()` devolve uma `Creature`, e o `mypy` não sabe que ela
tem `heal()`. Confirma antes com `isinstance(creature, HealCapability)`.

## Ex. 2: `ex2/` e `tournament.py` (Strategy)
Uma **estratégia** diz como uma criatura luta. Assim o torneio não precisa de
saber que capacidades cada uma tem.

**Em `ex2/`:** `BattleStrategy`, abstrata, com dois métodos abstratos:

| Método | Faz |
| --- | --- |
| `is_valid(creature) -> bool` | diz se a estratégia serve para a criatura |
| `act(creature)` | faz a criatura lutar. Se não servir, lança uma **exceção tua** com uma mensagem clara |

| Estratégia | Serve para | O `act` faz |
| --- | --- | --- |
| `NormalStrategy` | todas | ataca |
| `AggressiveStrategy` | as que têm `TransformCapability` | transforma, ataca, reverte |
| `DefensiveStrategy` | as que têm `HealCapability` | ataca, cura |

**Em `tournament.py`:** uma só função de batalha, que recebe uma lista de
adversários. Cada adversário é um tuplo `(fábrica, estratégia)`.
1. Cada um luta **uma vez** contra cada um dos outros. Com 3 adversários são 3
   lutas: 1-2, 1-3 e 2-3.
2. Em cada luta, as criaturas base descrevem-se e depois agem, cada uma com a
   sua estratégia.
3. Se uma estratégia não servir, mostra o erro e acaba esse torneio, sem o
   programa rebentar.

**Testa três torneios:**

| Torneio | Adversários |
| --- | --- |
| básico | Flame + Normal, Healing + Defensive |
| com erro | Flame + **Aggressive**, Healing + Defensive |
| com três | Aqua + Normal, Healing + Defensive, Transform + Aggressive |

```
Tournament 0 (basic)
*** Tournament ***
2 opponents involved

* Battle *
Flameling is a Fire type Creature
 vs.
Sproutling is a Grass type Creature
 now fight!
Flameling uses Ember!
Sproutling uses Vine Whip!
Sproutling heals itself for a small amount

Tournament 1 (error)
...
Battle error, aborting tournament: Invalid Creature 'Flameling' for this aggressive strategy
```
