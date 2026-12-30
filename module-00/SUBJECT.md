# Module 00: Growing Code

**Aprendes:** `print`, `input`, `if`, ciclos, recursão, type hints.

**Regras:** um ficheiro por exercício, só com a função pedida. Sem `main`, sem
código fora da função e sem validar entradas. Type hints obrigatórios só no
ex. 7. Os textos têm de ser iguais aos exemplos.
Testa com `python3 main.py`, ou `python3 main.py 2` para um só.

## Ex. 0: `ex0/ft_hello_garden.py`
**Autorizado:** `print()`. Mostra `Hello, Garden Community!`

## Ex. 1: `ex1/ft_garden_name.py`
**Autorizado:** `input()`, `print()`. Pede o nome do jardim e mostra-o.
```
Enter garden name: Rosas
Garden: Rosas
Status: Growing well!
```

## Ex. 2: `ex2/ft_plot_area.py`
**Autorizado:** `input()`, `int()`, `print()`. Área de um retângulo.
```
Enter length: 5
Enter width: 3
Plot area: 15
```

## Ex. 3: `ex3/ft_harvest_total.py`
**Autorizado:** `input()`, `int()`, `print()`. Soma três colheitas.
```
Day 1 harvest: 5
Day 2 harvest: 8
Day 3 harvest: 3
Total harvest: 16
```

## Ex. 4: `ex4/ft_plant_age.py`
**Autorizado:** `input()`, `int()`, `print()`. Pergunta
`Enter plant age in days: `. Com **mais de 60** dias mostra
`Plant is ready to harvest!`; senão, `Plant needs more time to grow.`

## Ex. 5: `ex5/ft_water_reminder.py`
**Autorizado:** `input()`, `int()`, `print()`. Pergunta
`Days since last watering: `. Com **mais de 2** mostra `Water the plants!`;
senão, `Plants are fine`

## Ex. 6: `ex6/ft_count_harvest_iterative.py` e `..._recursive.py`
**Autorizado:** `input()`, `int()`, `print()`, `range()`, função auxiliar na
recursiva. Duas funções com o mesmo resultado; a recursiva não usa ciclos.
```
Days until harvest: 3
Day 1
Day 2
Day 3
Harvest time!
```

## Ex. 7: `ex7/ft_seed_inventory.py`
**Autorizado:** `print()`, métodos de `str`. Verifica com `mypy`.
```python
def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
```
A função recebe uma semente, uma quantidade e uma unidade, e mostra **uma linha**.
Quem decide a frase é a **`unit`**; a semente pode ser qualquer uma, e aparece
com a primeira letra maiúscula.

| `unit` | Frase |
| --- | --- |
| `"packets"` | `<Semente> seeds: <quantidade> packets available` |
| `"grams"` | `<Semente> seeds: <quantidade> grams total` |
| `"area"` | `<Semente> seeds: covers <quantidade> square meters` |
| outra | só `Unknown unit type` |

Exemplos:

| Chamada | Mostra |
| --- | --- |
| `("tomato", 15, "packets")` | `Tomato seeds: 15 packets available` |
| `("carrot", 8, "grams")` | `Carrot seeds: 8 grams total` |
| `("lettuce", 12, "area")` | `Lettuce seeds: covers 12 square meters` |
| outra unidade | só `Unknown unit type` |
