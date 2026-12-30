# Module 02: Garden Guardian

**Aprendes:** `try`, `except`, `raise`, `finally`, erros próprios.

**Regras**
- Type hints em tudo, e `mypy` sem erros (exceto onde se diz o contrário).
- Cada ficheiro é um programa com os testes em `if __name__ == "__main__":`.
- Mostra casos que funcionam **e** casos que falham.
- O programa nunca rebenta: chega sempre à última linha.
- `try`, `except`, `raise` e `finally` são da linguagem, e podes usar qualquer
  exceção que já existe no Python (`ValueError`, `TypeError`, `Exception`...).
- Os textos podem ser diferentes dos exemplos.

---

## Ex. 0: `ex0/ft_first_exception.py`
**Autorizado:** `int()`, `print()`

Duas funções:

| Função | Faz |
| --- | --- |
| `input_temperature(temp_str: str) -> int` | converte o texto em `int` e devolve-o. **Não** apanha o erro |
| `test_temperature() -> None` | chama a anterior com `"25"` e com `"abc"`, apanha o erro e mostra-o |

O programa principal só chama `test_temperature()`.
```
=== Garden Temperature ===
Input data is '25'
Temperature is now 25°C
Input data is 'abc'
Caught input_temperature error: invalid literal for int() with base 10: 'abc'
All tests completed - program didn't crash!
```
**Pista:** `except ValueError as e:` guarda o erro em `e`, e `print(e)` mostra
a mensagem.

## Ex. 1: `ex1/ft_raise_exception.py`
**Autorizado:** `int()`, `print()`

Parte do ex. 0:
- `input_temperature` só aceita temperaturas de **0 a 40, inclusive**. Fora
  disso, lança (`raise`) uma exceção com uma mensagem que diz se está
  demasiado quente ou frio.
- `test_temperature` testa também `"100"` e `"-50"`.
```
=== Garden Temperature Checker ===
Input data is '25'
Temperature is now 25°C
Input data is 'abc'
Caught input_temperature error: invalid literal for int() with base 10: 'abc'
Input data is '100'
Caught input_temperature error: 100°C is too hot for plants (max 40°C)
Input data is '-50'
Caught input_temperature error: -50°C is too cold for plants (min 0°C)
All tests completed - program didn't crash!
```

## Ex. 2: `ex2/ft_different_errors.py`
**Autorizado:** `print()`, `open()`, `int()`

`garden_operations(operation_number: int) -> None` tem código errado **de
propósito**. Conforme o número, faz uma operação que provoca um erro:

| Número | O que faz | Erro |
| --- | --- | --- |
| 0 | converte `"abc"` em `int` | `ValueError` |
| 1 | divide por zero | `ZeroDivisionError` |
| 2 | abre um ficheiro que não existe | `FileNotFoundError` |
| 3 | soma um texto e um número | `TypeError` |
| outro | nada, só termina | nenhum |

A função não usa `raise` nem apanha os erros: é o próprio Python que os lança.

`test_error_types() -> None` chama-a com os números de 0 a 4, apanha cada erro,
diz qual foi e continua. Mostra também como **um só `try`** apanha vários tipos
de erro. Não podes usar `type()`.
```
=== Garden Error Types Demo ===
Testing operation 0...
Caught ValueError: invalid literal for int() with base 10: 'abc'
Testing operation 1...
Caught ZeroDivisionError: division by zero
Testing operation 2...
Caught FileNotFoundError: [Errno 2] No such file or directory: '/non/existent/file'
Testing operation 3...
Caught TypeError: can only concatenate str (not "int") to str
Testing operation 4...
Operation completed successfully
All error types tested successfully!
```
**Atenção:** o `mypy` queixa-se da linha do `TypeError`. É suposto: deixa-a.

**Pista:** um `try` pode ter vários `except`, e um `except (A, B) as e:` apanha
dois tipos.

## Ex. 3: `ex3/ft_custom_errors.py`
**Autorizado:** `print()`

Cria três exceções tuas:

| Classe | Herda de | Para |
| --- | --- | --- |
| `GardenError` | `Exception` | qualquer problema no jardim |
| `PlantError` | `GardenError` | problemas com plantas |
| `WaterError` | `GardenError` | problemas com água |

Cada uma tem uma **mensagem por omissão**, usada quando não dás nenhuma:
`PlantError()` fica, por exemplo, com `Unknown plant error`, e
`PlantError("The tomato plant is wilting!")` com o texto dado.

**Funções:** cria uma que lança `PlantError` e outra que lança `WaterError`.

**No teste:**
1. Apanha cada erro pelo seu tipo (`except PlantError`, `except WaterError`).
2. Volta a provocar os dois e apanha-os com `except GardenError`, para mostrar
   que apanha todos os que herdam dele.
```
=== Custom Garden Errors Demo ===
Testing PlantError...
Caught PlantError: The tomato plant is wilting!
Testing WaterError...
Caught WaterError: Not enough water in the tank!
Testing catching all garden errors...
Caught GardenError: The tomato plant is wilting!
Caught GardenError: Not enough water in the tank!
All custom error types work correctly!
```

## Ex. 4: `ex4/ft_finally_block.py`
**Autorizado:** `print()`, `str.capitalize()`

Copia o `PlantError` do ex. 3 e cria:

`water_plant(plant_name: str) -> None`
- Se o nome começar por maiúscula, mostra `Watering Tomato: [OK]`.
- Senão, lança `PlantError`.
- **Pista:** compara o nome com `plant_name.capitalize()`.

`test_watering_system()`
1. Mostra que abriu o sistema de rega.
2. Rega várias plantas com `water_plant`.
3. No primeiro erro, mostra-o, **para** e sai da função com `return`.
4. Fecha **sempre** o sistema, num bloco `finally`.

Testa duas vezes: só com nomes válidos, e com um inválido pelo meio. Podes
passar a lista de plantas como parâmetro.
```
=== Garden Watering System ===
Testing valid plants...
Opening watering system
Watering Tomato: [OK]
Watering Lettuce: [OK]
Watering Carrots: [OK]
Closing watering system
Testing invalid plants...
Opening watering system
Watering Tomato: [OK]
Caught PlantError: Invalid plant name to water: 'lettuce'
.. ending tests and returning to main
Closing watering system
Cleanup always happens, even with errors!
```
Repara: o `Closing` aparece **depois** do `return`. É para isso que serve o
`finally`.
