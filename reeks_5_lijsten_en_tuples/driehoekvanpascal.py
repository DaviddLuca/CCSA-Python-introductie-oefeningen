from math import prod, isqrt

def driehoek(r):
    assert isinstance(r, int) and r >= 0, 'ongeldig aantal rijen'
    rijen = []
    for _ in range(r):
        if not rijen:
            nieuwe_rij = [1]
        else:
            vorige = rijen[-1]
            links = [0] + vorige
            rechts = vorige + [0]
            nieuwe_rij = [a + b for a, b in zip(links, rechts)]
        rijen.append(nieuwe_rij)
    return rijen

def zeshoek(rij, kolom):
    assert isinstance(rij, int) and isinstance(kolom, int) and 1 < kolom < rij, 'ongeldige interne positie'
    d = driehoek(rij + 1)
    i = rij - 1
    j = kolom - 1
    return [d[i-1][j-1], d[i-1][j], d[i][j+1], d[i+1][j+1], d[i+1][j], d[i][j-1]]

def kwadraat (rij, kolom):
    getallen = zeshoek(rij, kolom)
    factoren = ' x '.join(map(str, getallen))
    product = prod(getallen)
    wortel = isqrt(product)
    return f'{factoren} = {product} = {wortel} x {wortel}'

# TEST
print(kwadraat(8, 4))
print(kwadraat(16, 7))
try:
    kwadraat(3, 3)
except AssertionError as fout:
    print('AssertionError:', fout)
print(zeshoek(8, 4))
print(driehoek(0))      # []
print(driehoek(5))      # 5 rijen
driehoek(-1)            # AssertionError: ongeldig aantal rijen
driehoek(3.14)          # AssertionError: ongeldig aantal rijen