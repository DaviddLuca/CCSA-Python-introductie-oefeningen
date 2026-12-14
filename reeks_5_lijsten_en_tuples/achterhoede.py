def zien(rij):
    resultaat = []
    for i in range(len(rij)):
        aantal = rij[:i].count('R')
        if aantal % 2 == 1:
            resultaat.append('R')
        else:
            resultaat.append('B')
    return tuple(resultaat)


def zeggen(rij):
    gezegd = []
    for i in reversed(range(len(rij))):
        aantal = gezegd.count('R')
        if aantal % 2 == 0:
            kleur = 'R' if rij[i] == 'R' else 'B'
        else:
            kleur = 'B' if rij[i] == 'R' else 'R'
        gezegd.append(kleur)
    return tuple(gezegd[::-1])

# TEST
print(zien(('R', 'B', 'R', 'R', 'B')) == ('B', 'R', 'R', 'B', 'R'))
print(zeggen(('B', 'R', 'R', 'B', 'R')) == ('R', 'B', 'R', 'R', 'R'))

print(zien(['R', 'R', 'B', 'R', 'R', 'B', 'R', 'B', 'R', 'R']) == ('B', 'R', 'B', 'B', 'R', 'B', 'B', 'R', 'R', 'B'))
print(zeggen(['B', 'R', 'B', 'B', 'R', 'B', 'B', 'R', 'R', 'B']) == ('R', 'R', 'B', 'R', 'R', 'B', 'R', 'B', 'R', 'B'))

print(zien('BBRBRBRBBRBR') == ('B', 'B', 'B', 'R', 'R', 'B', 'B', 'R', 'R', 'R', 'B', 'B'))
print(zeggen('BBRBRBRBBRBB') == ('B', 'R', 'R', 'R', 'R', 'R', 'R', 'B', 'R', 'R', 'B', 'B'))