# Module 04: Data Archivist

**Aprendes:** ler e escrever ficheiros, stdin/stdout/stderr, `with`.

**Regras**
- Type hints em tudo, e `mypy` sem erros.
- O programa nunca rebenta: trata os erros dos ficheiros.
- **`with` só no ex. 3.** Até lá, fecha tu cada ficheiro com `close()`.
- `str`, `int`, `float`, `list`, `dict`, `set`, `tuple` e os seus métodos são
  sempre permitidos.
- Os textos podem ser diferentes dos exemplos.

**Para testar,** cria um ficheiro `fragment.txt` com três linhas:
```
[FRAGMENT 001] First line
[FRAGMENT 002] Second line
[FRAGMENT 003] Third line
```
Para o erro de permissão, usa `/etc/shadow`: existe, mas não o podes ler.

---

## Ex. 0: `ex0/ft_ancient_text.py`
**Autorizado:** `import sys`, `sys.argv`, `len()`, `open()`, `import typing`,
`typing.IO`, `read()`, `close()`, `print()`

Recebe o nome de um ficheiro no argumento e mostra o conteúdo, como o `cat`.

| Caso | O que faz |
| --- | --- |
| Sem argumento | mostra como se usa |
| Não existe, ou sem permissão | mostra o erro e termina |
| Normal | mostra o conteúdo entre duas linhas `---`, fecha o ficheiro e diz que o fechou |

```
$ python3 ft_ancient_text.py
Usage: ft_ancient_text.py <file>

$ python3 ft_ancient_text.py foo
=== Cyber Archives Recovery ===
Accessing file 'foo'
Error opening file 'foo': [Errno 2] No such file or directory: 'foo'

$ python3 ft_ancient_text.py fragment.txt
=== Cyber Archives Recovery ===
Accessing file 'fragment.txt'
---
[FRAGMENT 001] First line
[FRAGMENT 002] Second line
[FRAGMENT 003] Third line
---
File 'fragment.txt' closed.
```
**Pista:** os erros de ficheiros são todos `OSError`. O conteúdo já traz as
mudanças de linha: `print(texto, end="")` não acrescenta outra.
**Sabe explicar:** que tipo devolve o `open()` (é para isso o `typing.IO`).

## Ex. 1: `ex1/ft_archive_creation.py`
**Autorizado:** o do ex. 0, mais `write()` e `input()`

Copia o ex. 0 e, depois de mostrar o ficheiro:
1. Cria um texto novo com um `#` no fim de **cada linha**, e mostra-o.
2. Pergunta o nome do ficheiro onde gravar.
3. Resposta vazia: não grava, e diz isso.
4. Senão, grava o texto novo e confirma. Se o ficheiro já existir, substitui-o.
   Trata também o erro de não conseguir gravar.
```
=== Cyber Archives Recovery & Preservation ===
Accessing file 'fragment.txt'
---
[FRAGMENT 001] First line
[FRAGMENT 002] Second line
[FRAGMENT 003] Third line
---
File 'fragment.txt' closed.
Transform data:
---
[FRAGMENT 001] First line#
[FRAGMENT 002] Second line#
[FRAGMENT 003] Third line#
---
Enter new file name (or empty): new.txt
Saving data to 'new.txt'
Data saved in file 'new.txt'.
```
Com resposta vazia, as últimas linhas são só `Not saving data.`. No fim,
confirma com `cat new.txt`.

## Ex. 2: `ex2/ft_stream_management.py`
**Autorizado:** o do ex. 1 **sem `input()`**, mais `sys.stdin`, `sys.stdout`,
`sys.stderr`, `readline()`, `flush()`

Os três canais, como em C: `stdin` (entrada), `stdout` (saída normal) e `stderr`
(erros). Copia o ex. 1 e muda duas coisas:
1. As mensagens de erro das exceções vão para o **stderr**, com o prefixo
   `[STDERR]`.
2. A resposta lê-se com `sys.stdin.readline()`, sem `input()`.

Se não conseguir gravar, mostra o erro no stderr e `Data not saved.` no stdout.
```
Enter new file name (or empty): /etc/passwd
Saving data to '/etc/passwd'
[STDERR] Error opening file '/etc/passwd': [Errno 13] Permission denied: '/etc/passwd'
Data not saved.
```
**Atenção**
- `readline()` devolve também o `\n` do Enter: tira-o antes de usar o nome.
- Uma pergunta sem `\n` no fim pode só aparecer depois de `flush()`.

**Confirma** que os erros vão pelo canal certo: com `2> erros.txt` deixam de
aparecer no ecrã e ficam no ficheiro.

## Ex. 3: `ex3/ft_vault_security.py`
**Autorizado:** `open()`, `read()`, `write()`, `print()`

`secure_archive()` lê ou grava um ficheiro, usando **`with`**, que o fecha
sozinho mesmo quando há um erro.

| Parâmetro | Tipo | |
| --- | --- | --- |
| nome do ficheiro | `str` | obrigatório |
| ação | `int` ou `str`, à tua escolha | opcional: ler (por omissão) ou gravar |
| conteúdo | `str` | opcional: o texto a gravar |

Devolve **sempre** um `tuple[bool, str]`, e nunca lança exceções:

| Situação | Devolve |
| --- | --- |
| Leu | `(True, conteúdo do ficheiro)` |
| Gravou | `(True, mensagem de sucesso)` |
| Falhou | `(False, mensagem do erro)` |

**No teste,** mostra o tuplo devolvido em quatro casos: ficheiro que não existe,
ficheiro sem permissão, leitura normal, e gravação do conteúdo lido num ficheiro
novo.
```
=== Cyber Archives Security ===
Using 'secure_archive' to read from a nonexistent file:
(False, "[Errno 2] No such file or directory: '/not/existing/file'")
Using 'secure_archive' to read from an inaccessible file:
(False, "[Errno 13] Permission denied: '/etc/shadow'")
Using 'secure_archive' to read from a regular file:
(True, '[FRAGMENT 001] First line\n[FRAGMENT 002] Second line\n...')
Using 'secure_archive' to write previous content to a new file:
(True, 'Content successfully written to file')
```
