# Module 09: Cosmic Data (opcional)

**Aprendes:** Pydantic 2, a validação usada no FastAPI.

**Regras**
- Type hints em tudo, e `mypy` sem erros.
- Usa um ambiente virtual e a sintaxe do Pydantic **2**: nada de `@validator`.
- A biblioteca padrão (`datetime`, `enum`, `json`...) é permitida.
- Cada programa tem um `main()` que mostra um caso válido e um inválido.
- Inventa tu os dados de teste.

**Instalar,** a partir da pasta principal:
`.venv/bin/pip install pydantic`

**O essencial**
```python
from pydantic import BaseModel, Field, ValidationError


class Cat(BaseModel):
    name: str = Field(min_length=1, max_length=20)
    age: int = Field(ge=0, le=30)          # ge: >=   le: <=
    nickname: str | None = None            # opcional


try:
    Cat(name="Tom", age=99)
except ValidationError as e:
    print(e.errors()[0]["msg"])
```
Não escreves `__init__` nem validações à mão: o Pydantic confirma os tipos e os
limites quando crias o objeto. Se algo falhar, lança `ValidationError`.

---

## Ex. 0: `ex0/space_station.py`
Modelo `SpaceStation`:

| Campo | Tipo | Regra |
| --- | --- | --- |
| `station_id` | `str` | 3 a 10 caracteres |
| `name` | `str` | 1 a 50 caracteres |
| `crew_size` | `int` | 1 a 20 |
| `power_level` | `float` | 0.0 a 100.0 |
| `oxygen_level` | `float` | 0.0 a 100.0 |
| `last_maintenance` | `datetime` | |
| `is_operational` | `bool` | `True` por omissão |
| `notes` | `str` | opcional, até 200 caracteres |

**No `main()`:** cria uma estação válida e mostra os dados; depois tenta criar
uma com `crew_size` acima de 20 e mostra a mensagem do erro.
```
Space Station Data Validation
========================================
Valid station created:
ID: ISS001
Name: International Space Station
Crew: 6 people
Power: 85.5%
Oxygen: 92.3%
Status: Operational
========================================
Expected validation error:
Input should be less than or equal to 20
```
**Experimenta:** o que acontece se deres a data em texto,
`"2024-01-15T10:30:00"`? E `crew_size="6"`?

## Ex. 1: `ex1/alien_contact.py`
`ContactType` é um `Enum` com `radio`, `visual`, `physical` e `telepathic`.

Modelo `AlienContact`:

| Campo | Tipo | Regra |
| --- | --- | --- |
| `contact_id` | `str` | 5 a 15 caracteres |
| `timestamp` | `datetime` | |
| `location` | `str` | 3 a 100 caracteres |
| `contact_type` | `ContactType` | |
| `signal_strength` | `float` | 0.0 a 10.0 |
| `duration_minutes` | `int` | 1 a 1440 |
| `witness_count` | `int` | 1 a 100 |
| `message_received` | `str` | opcional, até 500 caracteres |
| `is_verified` | `bool` | `False` por omissão |

**Regras que juntam vários campos,** num método com
`@model_validator(mode="after")`:
1. O `contact_id` começa por `AC`.
2. Um contacto `physical` tem de estar verificado.
3. Um contacto `telepathic` precisa de pelo menos 3 testemunhas.
4. Um sinal **acima de 7.0** tem de trazer mensagem.

O método corre depois das validações dos campos. Se uma regra falhar, faz
`raise ValueError("...")` com uma mensagem clara. No fim, devolve `self`.

**No `main()`:** mostra um contacto válido e um telepático com poucas
testemunhas.
```
Alien Contact Log Validation
======================================
Valid contact report:
ID: AC_2024_001
Type: radio
Location: Area 51, Nevada
Signal: 8.5/10
Duration: 45 minutes
Witnesses: 5
Message: 'Greetings from Zeta Reticuli'
======================================
Expected validation error:
Telepathic contact requires at least 3 witnesses
```
O Pydantic põe `Value error, ` antes da tua mensagem. Podes deixar ou tirar.

## Ex. 2: `ex2/space_crew.py`
Um modelo pode ter outros modelos dentro. `Rank` é um `Enum` com `cadet`,
`officer`, `lieutenant`, `captain` e `commander`.

Modelo `CrewMember`:

| Campo | Tipo | Regra |
| --- | --- | --- |
| `member_id` | `str` | 3 a 10 caracteres |
| `name` | `str` | 2 a 50 caracteres |
| `rank` | `Rank` | |
| `age` | `int` | 18 a 80 |
| `specialization` | `str` | 3 a 30 caracteres |
| `years_experience` | `int` | 0 a 50 |
| `is_active` | `bool` | `True` por omissão |

Modelo `SpaceMission`:

| Campo | Tipo | Regra |
| --- | --- | --- |
| `mission_id` | `str` | 5 a 15 caracteres |
| `mission_name` | `str` | 3 a 100 caracteres |
| `destination` | `str` | 3 a 50 caracteres |
| `launch_date` | `datetime` | |
| `duration_days` | `int` | 1 a 3650 |
| `crew` | `list[CrewMember]` | 1 a 12 elementos |
| `mission_status` | `str` | `"planned"` por omissão |
| `budget_millions` | `float` | 1.0 a 10000.0 |

**Regras da missão,** com `@model_validator(mode="after")`:
1. O `mission_id` começa por `M`.
2. Há pelo menos um `commander` ou `captain`.
3. Se durar **mais de 365 dias**, pelo menos metade da tripulação tem 5 ou mais
   anos de experiência.
4. Todos os tripulantes estão ativos.

**No `main()`:** mostra uma missão válida, com cada tripulante, e uma inválida.
```
Space Mission Crew Validation
=========================================
Valid mission created:
Mission: Mars Colony Establishment
ID: M2024_MARS
Destination: Mars
Duration: 900 days
Budget: $2500.0M
Crew size: 3
Crew members:
- Sarah Connor (commander) - Mission Command
- John Smith (lieutenant) - Navigation
- Alice Johnson (officer) - Engineering
=========================================
Expected validation error:
Mission must have at least one Commander or Captain
```
**Experimenta:** o que acontece à missão se um dos tripulantes for inválido?
