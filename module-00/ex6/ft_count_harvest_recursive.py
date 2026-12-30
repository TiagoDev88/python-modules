def help_count(day: int, total: int) -> None:
    if day <= total:
        print(f"Day {day}")
        help_count(day + 1, total)


def ft_count_harvest_recursive() -> None:
    days = int(input("Days until harvest: "))
    help_count(1, days)
    print("Harvest time!")
