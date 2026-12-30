# Module 10: FuncMage (opcional)

**Aprendes:** lambda, funções de ordem superior, closures, `functools`,
decorators.

**Regras**
- Type hints em tudo, e `mypy` sem erros. `Callable` importa-se de
  `collections.abc`.
- Podes usar `typing`, `itertools`, e as funções e tipos do Python. `functools`,
  `operator` e outros módulos, só onde o exercício o diz.
- Proibido: bibliotecas externas, ficheiros, `eval()`, `exec()` e variáveis
  globais.
- Cada ficheiro tem testes em `if __name__ == "__main__":` que mostram **todas**
  as funções a trabalhar.
- Inventa tu os dados de teste. Os textos podem ser diferentes dos exemplos,
  exceto os que as funções têm de devolver.

---

## Ex. 0: `ex0/lambda_spells.py`
**Autorizado:** `map`, `filter`, `sorted`, `min`, `max`, `round`, `sum`, `len`

Uma `lambda` é uma função sem nome, de uma linha: `lambda x: x * 2`. Usa-as em
todas as transformações, em vez de criares funções auxiliares com `def`.

| Função | Faz |
| --- | --- |
| `artifact_sorter(artifacts: list[dict]) -> list[dict]` | ordena por `power`, do maior para o menor, com `sorted` |
| `power_filter(mages: list[dict], min_power: int) -> list[dict]` | fica só com os que têm `power >= min_power`, com `filter` |
| `spell_transformer(spells: list[str]) -> list[str]` | `"fireball"` → `"* fireball *"`, com `map` |
| `mage_stats(mages: list[dict]) -> dict` | devolve `max_power`, `min_power` e `avg_power` (média com 2 casas) |

**Os dados:**
```python
artifact = {"name": "Fire Staff", "power": 92, "type": "weapon"}
mage = {"name": "Alex", "power": 80, "element": "fire"}
```
```
Testing artifact sorter...
Fire Staff (92 power) comes before Crystal Orb (85 power)
Testing spell transformer...
* fireball * * heal * * shield *
```
**Atenção:** `map` e `filter` não devolvem listas; converte com `list()`.

## Ex. 1: `ex1/higher_magic.py`
**Autorizado:** `callable()`, `Callable`

Em Python, uma função pode ser guardada, passada e devolvida como outro valor.
Todos os feitiços têm esta forma:
```python
def heal(target: str, power: int) -> str:
    return f"Heal restores {target} for {power} HP"
```
Cria dois ou três e estas funções. Cada uma **devolve uma função nova**, que se
chama com `(target, power)`:

| Função | O que faz a função nova |
| --- | --- |
| `spell_combiner(spell1: Callable, spell2: Callable) -> Callable` | chama os dois e devolve um tuplo com os dois resultados |
| `power_amplifier(base_spell: Callable, multiplier: int) -> Callable` | chama o feitiço com o `power` multiplicado |
| `conditional_caster(condition: Callable, spell: Callable) -> Callable` | se `condition(target, power)` for verdade, chama o feitiço; senão, devolve `"Spell fizzled"` |
| `spell_sequence(spells: list[Callable]) -> Callable` | chama todos, por ordem, e devolve a lista dos resultados |

```python
mega_heal = power_amplifier(heal, 3)
mega_heal("Dragon", 10)     # Heal restores Dragon for 30 HP
```
**Sabe explicar:** para que serve o `callable()`.

## Ex. 2: `ex2/scope_mysteries.py`
**Autorizado:** `nonlocal`

Uma **closure** é uma função que se lembra das variáveis de onde foi criada.

| Função | Devolve |
| --- | --- |
| `mage_counter() -> Callable` | uma função que conta as suas chamadas: 1, 2, 3... Dois contadores são independentes |
| `spell_accumulator(initial_power: int) -> Callable` | uma função que soma o valor recebido ao total e devolve o novo total |
| `enchantment_factory(enchantment_type: str) -> Callable` | uma função que recebe um item e devolve `"<tipo> <item>"` |
| `memory_vault() -> dict[str, Callable]` | um dicionário com duas funções, `"store"` e `"recall"` |

No `memory_vault`, `store(key, value)` guarda e `recall(key)` devolve o valor,
ou `"Memory not found"`. As duas partilham a mesma memória, que não se vê de
fora.
```
Testing mage counter...
counter_a call 1: 1
counter_a call 2: 2
counter_b call 1: 1
Testing spell accumulator...
Base 100, add 20: 120
Base 100, add 30: 150
Testing enchantment factory...
Flaming Sword
Frozen Shield
Testing memory vault...
Store 'secret' = 42
Recall 'secret': 42
Recall 'unknown': Memory not found
```
**Sabe explicar:** porque é que `global` é proibido e `nonlocal` não.

## Ex. 3: `ex3/functools_artifacts.py`
**Autorizado:** `functools`, `operator`

**`spell_reducer(spells: list[int], operation: str) -> int`**
- Junta todos os valores num só, com `functools.reduce`.
- Operações: `"add"`, `"multiply"`, `"max"`, `"min"`. Usa `operator.add` e
  `operator.mul`.
- Lista vazia: devolve 0. Operação desconhecida: trata o erro.

**`partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]`**
- Recebe uma função tua `(power: int, element: str, target: str) -> str`.
- Devolve três versões feitas com `functools.partial`, já com `power=50` e um
  elemento diferente em cada. Só fica a faltar o alvo:
```python
enchants = partial_enchanter(enchant)
enchants["fire"](target="Sword")
```

**`memoized_fibonacci(n: int) -> int`**
- Devolve o número de Fibonacci de ordem `n`, com `@functools.lru_cache`.
- Mostra que a cache funciona com `memoized_fibonacci.cache_info()`.

**`spell_dispatcher() -> Callable[[Any], str]`**
- Devolve uma função feita com `@functools.singledispatch`, que muda conforme o
  tipo do que recebe:

| Recebe | Devolve |
| --- | --- |
| `int` | `Damage spell: 42 damage` |
| `str` | `Enchantment: fireball` |
| `list` | `Multi-cast: 3 spells` |
| outro | `Unknown spell type` |

```
Testing spell reducer...          # com [10, 20, 30, 40]
Sum: 100
Product: 240000
Max: 40
Testing memoized fibonacci...
Fib(0): 0
Fib(1): 1
Fib(10): 55
Fib(15): 610
```

## Ex. 4: `ex4/decorator_mastery.py`
**Autorizado:** `functools.wraps`, `staticmethod`, `time`

Um **decorator** recebe uma função e devolve outra que a envolve. `@spell_timer`
por cima de `def fireball()` é o mesmo que `fireball = spell_timer(fireball)`.
Usa `functools.wraps` em todos.

**`spell_timer(func: Callable) -> Callable`**
- Antes, mostra `Casting fireball...` (o nome da função).
- Depois, mostra `Spell completed in 0.101 seconds` (3 casas).
- Devolve o resultado da função.

**`power_validator(min_power: int) -> Callable`** (usa-se `@power_validator(10)`)
- Se `power >= min_power`, corre a função normalmente.
- Senão, não a corre e devolve `Insufficient power for this spell`.

**`retry_spell(max_attempts: int) -> Callable`**
- Se a função lançar uma exceção, tenta outra vez, até `max_attempts` tentativas.
- Entre tentativas, mostra `Spell failed, retrying... (attempt 1/3)`.
- Se uma resultar, devolve o resultado. Se falharem todas, devolve
  `Spell casting failed after 3 attempts`.

**Classe `MageGuild`**

| Método | Faz |
| --- | --- |
| `validate_mage_name(name: str) -> bool` | `@staticmethod`. `True` se tiver 3 ou mais caracteres, só letras e espaços |
| `cast_spell(self, spell_name: str, power: int) -> str` | usa `@power_validator(min_power=10)`. Devolve `Successfully cast Lightning with 15 power` |

```
Testing spell timer...
Casting fireball...
Spell completed in 0.101 seconds
Result: Fireball cast!
Testing retrying spell...
Spell failed, retrying... (attempt 1/3)
Spell failed, retrying... (attempt 2/3)
Spell casting failed after 3 attempts
Testing MageGuild...
True
False
Successfully cast Lightning with 15 power
Insufficient power for this spell
```
**Atenção:** o `power_validator` tem de descobrir qual dos argumentos é o
`power`, e num método o primeiro é o `self`. Uma forma simples é pôr o `power`
sempre em último. Usa `time.sleep(0.1)` para o tempo se notar.
