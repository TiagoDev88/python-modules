# Module 05: Code Nexus

**Aprendes:** classes abstratas, polimorfismo, protocolos.

**Regras**
- Type hints em tudo, e `mypy` sem erros (exceto onde se diz o contrário).
- Só podes importar `abc` e `typing`. Todas as funções e tipos do Python são
  permitidos.
- Trata os erros: dados errados não podem estragar os que já lá estão.
- **Cada exercício parte do anterior:** copia o código para o ficheiro novo.
- Os textos podem ser diferentes dos exemplos.

**Vens de C++:** `ABC` com `@abstractmethod` são métodos virtuais puros. Um
`Protocol` não precisa de herança: basta ter os métodos certos.

---

## Ex. 0: `ex0/data_processor.py`

Um processador recebe dados, guarda-os como texto e devolve-os por ordem de
chegada.

**`DataProcessor`**, abstrata (herda de `ABC`):

| Método | |
| --- | --- |
| `validate(self, data: Any) -> bool` | abstrato: "sei tratar estes dados?" |
| `ingest(self, data: Any) -> None` | abstrato: converte em texto e guarda |
| `output(self) -> tuple[int, str]` | **normal**, escrito só aqui: tira o dado mais antigo e devolve-o com o seu número |

O número é a ordem em que o dado entrou **nesse** processador: 0, 1, 2... Não
volta ao início quando se tiram dados.

**Três classes que herdam dela:**

| Classe | Aceita | Guarda |
| --- | --- | --- |
| `NumericProcessor` | `int`, `float`, ou uma lista deles (mesmo misturados) | `"42"` |
| `TextProcessor` | `str`, ou lista de `str` | `"Hello"` |
| `LogProcessor` | `dict` com chaves e valores `str`, ou lista deles | `"NOTICE: Connection to server"` |

- Uma lista guarda-se **elemento a elemento**: `[1, 2, 3]` são três dados.
- Os logs têm este formato:
  `{"log_level": "NOTICE", "log_message": "Connection to server"}`.
- `validate` tem a mesma assinatura em todas (`data: Any`).
- `ingest` declara, em cada classe, os tipos que **ela** aceita (por exemplo,
  `int | float | list[int | float]`). Se receber outra coisa, lança uma exceção.

**No teste,** para cada classe:
1. Chama `validate` com dados válidos e inválidos.
2. Junta dados com `ingest` e tira alguns com `output`.

Pelo menos uma vez, chama `ingest` com dados errados **sem validar antes** e
apanha a exceção. O `mypy` avisa dessa linha: é de propósito.
```
=== Code Nexus - Data Processor ===
Testing Numeric Processor...
Trying to validate input '42': True
Trying to validate input 'Hello': False
Test invalid ingestion of string 'foo' without prior validation:
Got exception: Improper numeric data
Processing data: [1, 2, 3, 4, 5]
Extracting 3 values...
Numeric value 0: 1
Numeric value 1: 2
Numeric value 2: 3
Testing Text Processor...
Trying to validate input '42': False
Processing data: ['Hello', 'Nexus', 'World']
Extracting 1 value...
Text value 0: Hello
Testing Log Processor...
Trying to validate input 'Hello': False
Processing data: [{'log_level': 'NOTICE', 'log_message': 'Connection to server'}]
Extracting 1 value...
Log entry 0: NOTICE: Connection to server
```

## Ex. 1: `ex1/data_stream.py`

`DataStream` recebe dados misturados e entrega cada um ao processador certo.

| Método | Faz |
| --- | --- |
| `register_processor(self, proc: DataProcessor) -> None` | junta um processador |
| `process_stream(self, stream: list[typing.Any]) -> None` | para cada elemento, procura um processador cujo `validate` o aceite e chama o `ingest`. Se nenhum aceitar, mostra um erro e continua |
| `print_processors_stats(self) -> None` | para cada processador: quantos dados recebeu no total e quantos ainda tem |

O `DataStream` **nunca** pergunta de que tipo são os dados nem o processador: só
usa `validate` e `ingest`. É essa a ideia do polimorfismo.

Um elemento do stream pode ser uma lista. Vai inteira para um processador, e
conta tantos dados quantos os que tem.

**No teste,** com estes dados:
```python
["Hello world", [3.14, -1, 2.71],
 [{"log_level": "WARNING", "log_message": "Telnet access!"},
  {"log_level": "INFO", "log_message": "User is connected"}],
 42, ["Hi", "five"]]
```
1. Mostra as estatísticas sem processadores.
2. Regista só o numérico, envia os dados e mostra as estatísticas.
3. Regista os outros dois, envia **os mesmos dados** outra vez e mostra-as.
4. Tira 3 números, 2 textos e 1 log com `output` e mostra-as.
```
=== Code Nexus - Data Stream ===
== DataStream statistics ==
No processor found, no data
Registering Numeric Processor
DataStream error - Can't process element in stream: Hello world
DataStream error - Can't process element in stream: [{'log_level': ...}]
DataStream error - Can't process element in stream: ['Hi', 'five']
== DataStream statistics ==
Numeric Processor: total 4 items processed, remaining 4 on processor
Registering other data processors
Send the same batch again
== DataStream statistics ==
Numeric Processor: total 8 items processed, remaining 8 on processor
Text Processor: total 3 items processed, remaining 3 on processor
Log Processor: total 2 items processed, remaining 2 on processor
Consume some elements: Numeric 3, Text 2, Log 1
== DataStream statistics ==
Numeric Processor: total 8 items processed, remaining 5 on processor
Text Processor: total 3 items processed, remaining 1 on processor
Log Processor: total 2 items processed, remaining 1 on processor
```

## Ex. 2: `ex2/data_pipeline.py`

Agora a saída: os dados são exportados por *plugins*.

```python
class ExportPlugin(Protocol):
    def process_output(self, data: list[tuple[int, str]]) -> None: ...
```
A lista tem os tuplos que o `output` devolve: `(número, texto)`.

**Método novo em `DataStream`:**
`output_pipeline(self, nb: int, plugin: ExportPlugin) -> None`

Para **cada** processador: tira até `nb` dados (se tiver menos, tira os que
houver) e entrega-os ao plugin, numa só lista.

**Dois plugins,** que **não** herdam de `ExportPlugin`. Constróis o texto à mão,
sem `import csv` nem `json`:

| Plugin | Mostra |
| --- | --- |
| CSV | os textos separados por vírgulas |
| JSON | `{"item_<número>": "<texto>", ...}` |

**No teste:** regista os três processadores, envia os dados do ex. 1, exporta 3
de cada em CSV, envia os dados abaixo, exporta 5 de cada em JSON. Mostra as
estatísticas entre cada passo.
```python
[21, ["I love AI", "Stay healthy"],
 [{"log_level": "ERROR", "log_message": "500 server crash"}],
 [32, 42, 64, 84, 128, 168], "World hello"]
```
```
Send 3 processed data from each processor to a CSV plugin:
CSV Output:
3.14,-1,2.71
CSV Output:
Hello world,Hi,five
CSV Output:
WARNING: Telnet access!,INFO: User is connected
== DataStream statistics ==
Numeric Processor: total 4 items processed, remaining 1 on processor
Text Processor: total 3 items processed, remaining 0 on processor
Log Processor: total 2 items processed, remaining 0 on processor
...
Send 5 processed data from each processor to a JSON plugin:
JSON Output:
{"item_3": "42", "item_4": "21", "item_5": "32", "item_6": "42", "item_7": "64"}
```
Repara que o JSON começa em `item_3`: os três primeiros já tinham saído.
