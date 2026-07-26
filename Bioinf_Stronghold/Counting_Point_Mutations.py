from pathlib import Path
FILENAME = Path("../rosalind.txt")


def Counting_Point_Mutations(content: str):
    s, t = content.strip().splitlines()
    # return sum(a != b for a, b in zip(s, t))
    return sum(1 for a, b in zip(s, t) if a != b)


with open(FILENAME, mode="r", encoding="utf-8") as file:
    content = file.read()

print(Counting_Point_Mutations(content))
