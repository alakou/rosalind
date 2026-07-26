from pathlib import Path
FILENAME = Path("../rosalind.txt")

# 
def structured_content(content: str) -> list[tuple[str, str]]:
    split_content = content.strip().lstrip(">").split("\n>")
    final_structure = []
    for item in split_content:
        label, *dna = item.splitlines()
        final_structure.append((label, "".join(dna)))
    return final_structure

def cg_percentage(dna: str) -> float:
    cg_counter = dna.count("C") + dna.count("G")
    return round((cg_counter / len(dna)) * 100, 6)


def Identifying_Unknown_DNA_Quickly(content) -> str:
    label, dna = max(structured_content(content), key=lambda v: cg_percentage(v[-1]))
    return f"{label}\n{cg_percentage(dna)}"


with open(FILENAME, mode="r", encoding="utf-8") as file:
    content = file.read()

print(Identifying_Unknown_DNA_Quickly(content))
