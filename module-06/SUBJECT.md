# Module 06: The Codex

**Aprendes:** módulos, pacotes, `__init__.py`, imports relativos e circulares.

**Regras**
- Type hints em tudo, e `mypy` sem erros (exceto onde se diz o contrário).
- Só importas ficheiros teus. Proibido mexer no `sys.path` e usar `eval()` ou
  `exec()`.
- As funções são simples e só devolvem texto: o que interessa são os imports.
- Crias tu os ficheiros e as pastas, aqui em `module-06/`, e corres tudo a
  partir daqui: `python3 ft_alembic_0.py`.

**No fim, a pasta fica assim:**
```
module-06/
├── elements.py
├── alchemy/
│   ├── __init__.py
│   ├── elements.py
│   ├── potions.py
│   ├── transmutation/
│   │   ├── __init__.py
│   │   └── recipes.py
│   └── grimoire/
│       ├── __init__.py
│       ├── light_spellbook.py
│       ├── light_validator.py
│       ├── dark_spellbook.py
│       └── dark_validator.py
├── ft_alembic_0.py ... ft_alembic_5.py
├── ft_distillation_0.py, ft_distillation_1.py
├── ft_transmutation_0.py ... ft_transmutation_2.py
└── ft_kaboom_0.py, ft_kaboom_1.py
```

**Três ideias para começar**
- Um ficheiro `.py` é um **módulo**. Uma pasta com `__init__.py` é um **pacote**.
- O `__init__.py` corre quando importas o pacote. O que ele importar fica
  disponível no pacote: é assim que escolhes o que se vê de fora.
- O `flake8` queixa-se de imports "por usar" no `__init__.py`. Resolve-se com
  uma lista `__all__ = ["nome", ...]`.

---

## Parte I: Alembic
**Os módulos:**

| Ficheiro | Função | Devolve |
| --- | --- | --- |
| `elements.py` | `create_fire()` | `Fire element created` |
| `elements.py` | `create_water()` | `Water element created` |
| `alchemy/elements.py` | `create_earth()` | `Earth element created` |
| `alchemy/elements.py` | `create_air()` | `Air element created` |

O `alchemy/__init__.py` expõe `create_air`, mas **não** `create_earth`.

**Os programas:** cada um importa de uma forma e mostra o resultado da função.

| Ficheiro | Forma de importar | Usa |
| --- | --- | --- |
| `ft_alembic_0.py` | `import ...`, do `elements.py` | fire |
| `ft_alembic_1.py` | `from ... import ...`, do `elements.py` | water |
| `ft_alembic_2.py` | `import ...`, do `alchemy/elements.py` | earth |
| `ft_alembic_3.py` | `from ... import ...`, do `alchemy/elements.py` | air |
| `ft_alembic_4.py` | `import alchemy` | air, e depois earth |
| `ft_alembic_5.py` | `from alchemy import ...` | air |

```
$ python3 ft_alembic_0.py
=== Alembic 0 ===
Using: 'import ...' structure to access elements.py
Testing create_fire: Fire element created
```
**No `ft_alembic_4.py`,** `alchemy.create_earth()` tem de **falhar** com
`AttributeError`, porque não está exposto. Podes apanhar o erro ou deixar
rebentar. O `mypy` também avisa: é de propósito.

## Parte II: Distillation
**`alchemy/potions.py`** usa os quatro elementos: dois do `elements.py` da raiz e
dois do `alchemy/elements.py`.

| Função | Devolve |
| --- | --- |
| `healing_potion()` | `Healing potion brewed with '<earth>' and '<air>'` |
| `strength_potion()` | `Strength potion brewed with '<fire>' and '<water>'` |

No lugar de `<earth>` fica o texto que `create_earth()` devolve, e igual para os
outros.

| Ficheiro | Forma de importar | Usa |
| --- | --- | --- |
| `ft_distillation_0.py` | `from ... import ...`, do `alchemy/potions.py` | as duas |
| `ft_distillation_1.py` | só `import alchemy` | `alchemy.strength_potion()` e `alchemy.heal()` |

`heal` é outro nome para `healing_potion`, dado no `__init__.py`.
```
$ python3 ft_distillation_1.py
=== Distillation 1 ===
Using: 'import alchemy' structure to access potions
Testing strength_potion: Strength potion brewed with 'Fire element created' and 'Water element created'
Testing heal alias: Healing potion brewed with 'Earth element created' and 'Air element created'
```

## Parte III: Transmutation
**`alchemy/transmutation/recipes.py`** tem `lead_to_gold()`, que devolve numa só
linha:
```
Recipe transmuting Lead to Gold: brew '<air>' and '<strength potion>' mixed with '<fire>'
```
Neste ficheiro usa pelo menos um import **absoluto** (`from alchemy.x import y`
ou `from elements import y`) e um **relativo** (`from ..x import y`: um ponto é
a pasta atual, dois são a de cima).

Os três programas chamam a mesma função, sempre com a forma `import ...`:

| Ficheiro | Importa | Chama |
| --- | --- | --- |
| `ft_transmutation_0.py` | o ficheiro `recipes.py` | `alchemy.transmutation.recipes.lead_to_gold()` |
| `ft_transmutation_1.py` | o pacote `transmutation` | `alchemy.transmutation.lead_to_gold()` |
| `ft_transmutation_2.py` | só `alchemy` | `alchemy.lead_to_gold()` |

Para os dois últimos funcionarem, tens de completar os `__init__.py`.
```
=== Transmutation 0 ===
Using file alchemy/transmutation/recipes.py directly
Testing lead to gold: Recipe transmuting Lead to Gold: brew 'Air element created' and 'Strength potion brewed with 'Fire element created' and 'Water element created'' mixed with 'Fire element created'
```

## Parte IV: Kaboom (imports circulares)
Há um import circular quando o ficheiro A importa o B e o B importa o A.

**Magia light,** que tem de funcionar:

| Ficheiro | Função | Faz |
| --- | --- | --- |
| `light_spellbook.py` | `light_spell_allowed_ingredients() -> list[str]` | devolve `earth`, `air`, `fire`, `water` |
| `light_spellbook.py` | `light_spell_record(spell_name: str, ingredients: str) -> str` | chama o validador e diz se o feitiço foi gravado ou rejeitado |
| `light_validator.py` | `validate_ingredients(ingredients: str) -> str` | devolve `<ingredientes> - VALID` ou `<ingredientes> - INVALID` |

- `ingredients` é um texto, como `"Earth, wind and fire"`. É válido se tiver
  **pelo menos um** dos ingredientes permitidos, sem ligar a maiúsculas.
- A lista de permitidos vem do `light_spellbook.py`. Por isso os dois ficheiros
  precisam um do outro: escolhe uma forma de evitar o ciclo.

**Magia dark,** que tem de rebentar: `dark_spellbook.py` e `dark_validator.py`
são cópias, com `dark_` no nome das funções do spellbook e os ingredientes
`bats`, `frogs`, `arsenic`, `eyeball`. Aqui os dois importam-se um ao outro **no
topo do ficheiro**, de propósito.

| Ficheiro | Faz |
| --- | --- |
| `ft_kaboom_0.py` | importa de `alchemy.grimoire` e grava um feitiço light, sem erros |
| `ft_kaboom_1.py` | importa diretamente o `dark_spellbook.py` e tenta gravar um feitiço. Tem de dar `ImportError` |

```
$ python3 ft_kaboom_0.py
=== Kaboom 0 ===
Using grimoire module directly
Testing record light spell: Spell recorded: Fantasy (Earth, wind and fire - VALID)

$ python3 ft_kaboom_1.py
=== Kaboom 1 ===
Access to alchemy/grimoire/dark_spellbook.py directly
...
ImportError: cannot import name 'dark_spell_allowed_ingredients' from partially
initialized module 'alchemy.grimoire.dark_spellbook' (most likely due to a
circular import)
```
**Atenção:** nenhum `__init__.py` pode importar os ficheiros dark, senão rebenta
tudo. Em `ft_kaboom_1.py`, os textos têm de aparecer antes do import: o `flake8`
queixa-se (E402) se ele estiver solto a meio do ficheiro, mas não se estiver
dentro de uma função.

**Sabe explicar:** pelo menos duas formas de evitar um import circular, e quando
usar imports absolutos ou relativos.
