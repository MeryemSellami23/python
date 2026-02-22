def harvest_helper(current: int, limit: int) -> None:
    if current > limit:
        print("Harvest time!")
        return
    print("Day", current)
    harvest_helper(current + 1, limit)


def ft_count_harvest_recursive() -> None:
    days = int(input("Days until harvest: "))
    harvest_helper(1, days)
