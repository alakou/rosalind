
from math import comb


def mendel(k: int, m: int, n: int) -> str:
    """
    AA -> homozygote = k
    Aa -> heterozygote = m
    aa -> homozygote recessif = n

    total individus -> T = k + m + n
    cas possible

    AA x AA - c(2 / k) 
    AA x Aa - c(1 / k) * c(1 / m) 
    AA x aa - c(1 / k) * c(1 / n)
    Aa x aa - c(1 / n) * c(1 / m)
    Aa x Aa - c(2 / m)


    on cherche la probabilité qu'un couple produise 
    un individus avec au moins phenotype dominant A

    """
    t = m + n + k

    cas_possible = comb(t, 2)
    c1 = comb(k, 2) * 1
    c2 = comb(k, 1) * comb(m,1) * 1
    c3 = comb(k, 1) * comb(n, 1) * 1
    c4 = comb(n, 1) * comb(m, 1) * (1/2) 
    c5 = comb(m, 2) * (3/4)

    cas_faborable = c1 + c2 + c3 + c4 + c5
    prob = cas_faborable / cas_possible

    return f"{prob:.5f}"


print(mendel(30, 21, 20))

