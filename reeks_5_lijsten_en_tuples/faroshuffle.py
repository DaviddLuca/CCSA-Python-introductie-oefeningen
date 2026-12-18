def nieuw_kaartspel(kleuren, waarden):
    kaarten = []
    for kleur in kleuren:
        for waarde in waarden:
            kaarten.append(kleur + waarde)
    return kaarten

def splits_kaartspel(kaarten):
    midden = len(kaarten) // 2
    return (kaarten[:midden], kaarten[midden:])

def faro_shuffle(deel1, deel2):
    resultaat = []
    for i in range(len(deel1)):
        resultaat.append(deel1[i])
        resultaat.append(deel2[i])
    if len(deel2) > len(deel1):
        resultaat.append(deel2[-1])
    return resultaat

# Test
print(nieuw_kaartspel(['dood ', 'liefde ', 'tijd '],['0', '1'])) # ['dood 0', 'dood 1', 'liefde 0', 'liefde 1', 'tijd 0', 'tijd 1']
print(nieuw_kaartspel(['blad ', 'steen ', 'schaar '],['1', '2', '3'])) #['blad 1', 'blad 2', 'blad 3', 'steen 1', 'steen 2', 'steen 3', 'schaar 1', 'schaar 2', 'schaar 3']
print(nieuw_kaartspel(['James '],['7'])) # ['James 7']
print(splits_kaartspel(['dood 0', 'dood 1', 'liefde 0', 'liefde 1', 'tijd 0', 'tijd 1']))# verwacht (['dood 0', 'dood 1', 'liefde 0'], ['liefde 1', 'tijd 0', 'tijd 1'])
print(splits_kaartspel(['James 7']))# verwacht ([], ['James 7'])
print(faro_shuffle(['dood 0', 'dood 1', 'liefde 0'], ['liefde 1', 'tijd 0', 'tijd 1'])) # ['dood 0', 'liefde 1', 'dood 1', 'tijd 0', 'liefde 0', 'tijd 1']
print(faro_shuffle(['blad 1', 'blad 2', 'blad 3', 'steen 1'], ['steen 2', 'steen 3', 'schaar 1', 'schaar 2', 'schaar 3']))# ['blad 1', 'steen 2', 'blad 2', 'steen 3', 'blad 3', 'schaar 1', 'steen 1', 'schaar 2', 'schaar 3']
print(faro_shuffle([], ['James 7']))# ['James 7']