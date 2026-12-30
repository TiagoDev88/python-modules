"""Testa os exercícios do módulo 00.

python3 main.py      testa todos
python3 main.py 2    testa só o exercício 2
"""
import ast
import builtins
import contextlib
import importlib.util
import io
import sys
from pathlib import Path
from typing import Any

ENTRADA = {"input", "int", "print"}
CONTAR = "Day 1\nDay 2\nDay 3\nHarvest time!"
# exercício, função, autorizadas, [(argumentos, respostas, saída esperada)]
Caso = tuple[tuple[Any, ...], list[str], str]
TESTES: list[tuple[int, str, set[str], list[Caso]]] = [
    (0, "ft_hello_garden", {"print"}, [
        ((), [], "Hello, Garden Community!")]),
    (1, "ft_garden_name", {"input", "print"}, [
        ((), ["Rosas"], "Garden: Rosas\nStatus: Growing well!")]),
    (2, "ft_plot_area", ENTRADA, [((), ["5", "3"], "Plot area: 15")]),
    (3, "ft_harvest_total", ENTRADA, [
        ((), ["5", "8", "3"], "Total harvest: 16")]),
    (4, "ft_plant_age", ENTRADA, [
        ((), ["61"], "Plant is ready to harvest!"),
        ((), ["60"], "Plant needs more time to grow.")]),
    (5, "ft_water_reminder", ENTRADA, [
        ((), ["3"], "Water the plants!"), ((), ["2"], "Plants are fine")]),
    (6, "ft_count_harvest_iterative", ENTRADA | {"range"}, [
        ((), ["3"], CONTAR)]),
    (6, "ft_count_harvest_recursive", ENTRADA | {"range"}, [
        ((), ["3"], CONTAR)]),
    (7, "ft_seed_inventory", {"print"}, [
        (("tomato", 15, "packets"), [],
         "Tomato seeds: 15 packets available"),
        (("carrot", 8, "grams"), [], "Carrot seeds: 8 grams total"),
        (("lettuce", 12, "area"), [],
         "Lettuce seeds: covers 12 square meters"),
        (("corn", 1, "boxes"), [], "Unknown unit type")]),
]


def ver_regras(codigo: str, nome: str, autorizadas: set[str]) -> str:
    """Devolve a primeira regra quebrada, ou texto vazio."""
    arvore = ast.parse(codigo)
    for bloco in arvore.body:
        docstring = isinstance(bloco, ast.Expr) and isinstance(
            bloco.value, ast.Constant)
        if not isinstance(bloco, ast.FunctionDef) and not docstring:
            return f"linha {bloco.lineno}: há código fora da função"
    for no in ast.walk(arvore):
        if isinstance(no, ast.Call) and isinstance(no.func, ast.Name):
            chamada = no.func.id
            if hasattr(builtins, chamada) and chamada not in autorizadas:
                return f"linha {no.lineno}: {chamada}() não é autorizado"
        if nome.endswith("recursive") and isinstance(no, (ast.For, ast.While)):
            return f"linha {no.lineno}: a versão recursiva não pode ter ciclos"
    return ""


def testar(ex: int, nome: str, autorizadas: set[str],
           casos: list[Caso]) -> str:
    """Corre um exercício e devolve o problema encontrado, ou texto vazio."""
    ficheiro = Path(__file__).parent / f"ex{ex}" / f"{nome}.py"
    if not ficheiro.exists():
        return "por fazer"
    problema = ver_regras(ficheiro.read_text("utf-8"), nome, autorizadas)
    if problema:
        return problema
    spec = importlib.util.spec_from_file_location(nome, ficheiro)
    if spec is None or spec.loader is None:
        return "não consegui abrir o ficheiro"
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    funcao = getattr(modulo, nome, None)
    if funcao is None:
        return f"não encontrei a função {nome}"
    for argumentos, respostas, esperado in casos:
        fila = iter(respostas)
        setattr(modulo, "input", lambda pergunta="": next(fila))
        saida = io.StringIO()
        with contextlib.redirect_stdout(saida):
            funcao(*argumentos)
        obtido = saida.getvalue().rstrip("\n")
        if obtido != esperado:
            return (f"com {respostas or argumentos}\n"
                    f"    esperado: {esperado!r}\n    obtido:   {obtido!r}")
    return ""


def main() -> None:
    """Testa tudo, ou só o exercício pedido."""
    sys.dont_write_bytecode = True
    for ex, nome, autorizadas, casos in TESTES:
        if len(sys.argv) > 1 and sys.argv[1] != str(ex):
            continue
        try:
            problema = testar(ex, nome, autorizadas, casos)
        except StopIteration:
            problema = "chamaste input() vezes a mais"
        except Exception as erro:
            problema = f"{type(erro).__name__}: {erro}"
        marca = "OK " if not problema else "-- "
        print(f"{marca} ex{ex} {nome}{': ' if problema else ''}{problema}")


if __name__ == "__main__":
    main()
