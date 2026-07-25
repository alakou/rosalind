from pathlib import Path

FILENAME = Path("../rosalind.txt")


def Rabbits_and_Recurrence_Relations(n: int, k: int) -> int:
    if n < 3:
        return 1
    return Rabbits_and_Recurrence_Relations(n-1, k) + (k * Rabbits_and_Recurrence_Relations(n-2, k))


with open(FILENAME, mode="r", encoding="utf-8") as file:
    n, k = map(int, file.read().strip().split(" "))

print(Rabbits_and_Recurrence_Relations(n, k))
