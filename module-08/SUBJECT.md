# Module 08: The Matrix

**Aprendes:** ambientes virtuais, dependências, configuração e segredos.

**Regras**
- Type hints em tudo, e `mypy` sem erros (exceto no ex. 1, ver abaixo).
- O programa nunca rebenta: trata os erros.
- Testa cada programa em ambientes diferentes: dentro e fora de um ambiente
  virtual, com e sem as bibliotecas.
- **Nunca** ponhas o ambiente virtual nem o `.env` no Git.
- Os textos podem ser diferentes dos exemplos.

**Antes de começar:** se o terminal já mostra `(.venv)`, corre `deactivate`.
Para criar e usar um ambiente:
```bash
python3 -m venv matrix_env
source matrix_env/bin/activate
deactivate                        # para sair
```

---

## Ex. 0: `ex0/construct.py`
**Autorizado:** módulos `sys`, `os`, `site`, e `print()`

Descobre se está a correr dentro de um ambiente virtual e mostra informação
diferente em cada caso.

| | Fora | Dentro |
| --- | --- | --- |
| Caminho do Python usado | sim | sim |
| Nome do ambiente | `None detected` | sim |
| Caminho do ambiente | | sim |
| Onde se instalam os pacotes | sim (globais) | sim (do ambiente) |
| Instruções para criar e ativar um | sim | |

```
$ python3 construct.py
MATRIX STATUS: You're still plugged in
Current Python: /usr/bin/python3
Virtual Environment: None detected
WARNING: You're in the global environment!
Global package path: /usr/lib/python3.14/site-packages
To enter the construct, run:
python3 -m venv matrix_env
source matrix_env/bin/activate
Then run this program again.

(matrix_env) $ python3 construct.py
MATRIX STATUS: Welcome to the construct
Current Python: /caminho/matrix_env/bin/python3
Virtual Environment: matrix_env
Environment Path: /caminho/matrix_env
SUCCESS: You're in an isolated environment!
Package installation path:
/caminho/matrix_env/lib/python3.14/site-packages
```
**Pistas:** dentro de um ambiente, `sys.prefix` é diferente de
`sys.base_prefix`. Vê também `sys.executable`, `os.path.basename()` e
`site.getsitepackages()`.

## Ex. 1: `ex1/loading.py`, `requirements.txt`, `pyproject.toml`
**Autorizado:** `pandas`, `requests`, `matplotlib`, `numpy`, `sys`, `importlib`

Um programa de análise de dados que não rebenta se faltarem bibliotecas.

1. **Verifica as bibliotecas:** para `pandas`, `numpy` e `matplotlib`, mostra a
   versão instalada ou diz que falta. Faz isto numa função.
2. **Se faltar alguma:** explica como instalar com `pip` e com Poetry, e termina.
3. **Se estiverem todas:**
   - gera os dados com `numpy` (por exemplo, 1000 valores à sorte). Não podem
     vir de uma lista escrita à mão nem de `range()`;
   - analisa-os com `pandas` (média, máximo, mínimo...);
   - faz um gráfico com `matplotlib` e grava-o em `matrix_analysis.png`.
4. **Mostra a diferença entre `pip` e Poetry** no próprio programa.

`requests` só é preciso se quiseres ir buscar dados a uma API.

**Os dois ficheiros de dependências:**

| Ficheiro | Usado por | Instalar | Correr |
| --- | --- | --- | --- |
| `requirements.txt` | pip | `pip install -r requirements.txt` | `python3 loading.py` |
| `pyproject.toml` | Poetry | `poetry install` | `poetry run python loading.py` |

```
LOADING STATUS: Loading programs...
Checking dependencies:
[OK] pandas (2.1.0) - Data manipulation ready
[OK] numpy (1.25.0) - Numerical computation ready
[OK] matplotlib (3.7.2) - Visualization ready
Analyzing Matrix data...
Processing 1000 data points...
Generating visualization...
Analysis complete!
Results saved to: matrix_analysis.png
```
**Atenção**
- Um `import pandas` no topo rebenta se não estiver instalado. Usa
  `importlib.import_module()` dentro de um `try`.
- Só neste exercício aceitam-se erros de `flake8` e `mypy`, e só dos imports.
- Testa num ambiente virtual vazio e depois com tudo instalado.

## Ex. 2: `ex2/oracle.py`, `requirements.txt`, `.env.example`, `.gitignore`
**Autorizado:** `os`, `sys`, `python-dotenv`, ficheiros

Lê a configuração de fora do código, das variáveis de ambiente ou de um ficheiro
`.env`:

| Variável | Para |
| --- | --- |
| `MATRIX_MODE` | `development` ou `production` |
| `DATABASE_URL` | ligação à base de dados |
| `API_KEY` | chave secreta |
| `LOG_LEVEL` | detalhe das mensagens, como `DEBUG` |
| `ZION_ENDPOINT` | endereço de um serviço |

1. Carrega o `.env` com `load_dotenv()`, da biblioteca `python-dotenv`. Não
   escrevas tu o código que lê o ficheiro.
2. Avisa de cada variável em falta, sem rebentar. Podes usar um valor por
   omissão quando fizer sentido.
3. O modo tem de mudar alguma coisa **que se veja** (por exemplo, em `production`
   exigir a `API_KEY`).
4. As variáveis de ambiente ganham ao `.env`.
5. **Nunca** mostres a chave: diz só se existe ou não.
6. Não te ligas a nada de verdade: basta mostrar a configuração.

**Os ficheiros:**

| Ficheiro | Conteúdo | Vai para o Git? |
| --- | --- | --- |
| `.env.example` | as cinco variáveis, com valores de exemplo | sim |
| `.env` | os teus valores | **não** |
| `.gitignore` | pelo menos `.env` | sim |
| `requirements.txt` | `python-dotenv` | sim |

**Testa os três casos:**
```bash
python3 oracle.py                                          # avisa do que falta
cp .env.example .env && python3 oracle.py                  # lê do .env
MATRIX_MODE=production API_KEY=teste python3 oracle.py     # ganha ao .env
```
```
ORACLE STATUS: Reading the Matrix...
Configuration loaded:
Mode: development
Database: Connected to local instance
API Access: Authenticated
Log Level: DEBUG
Zion Network: Online
Environment security check:
[OK] No hardcoded secrets detected
[OK] .env file properly configured
[OK] Production overrides available
```
**Sabe explicar:** porque é que o `.env` não pode ir para o Git.
