import csv
from pathlib import Path

filename = Path("../rosalind.txt")

rna = "AUGGCCAUGGCGCCCAGAACUGAGAUCAAUAGUACCCGUAUUAACGGGUGA"

with open(filename, "rt", encoding="utf8") as file:
    lines = file.readlines()
arr = []
for l in lines:
    l = l.strip()
    s = l.split(" ")
    s = [v for v in s if v]
    arr.append(s)
    
tab = []    
for v in arr: 
    for u in range(0, len(v), 2):
        cp = v[u:u+2]
        tab.append(cp)
print(tab)
