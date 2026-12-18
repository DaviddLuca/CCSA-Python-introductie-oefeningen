pijltoetsen = ['<', 'v', '>', '^']
tegengesteld = {
    '<':'>',
    'v':'^',
    '>':'<',
    '^':'v'
}

def beweeg(positie, toets):
    x, y = positie
    if toets not in pijltoetsen:
        print('ERROR, geen geldige pijltoets')
    elif toets == '<':
        positie = (x - 1, y)
    elif toets == 'v':
        positie = (x, y - 1)
    elif toets == '>':
        positie = (x + 1, y)
    else:
        positie = (x, y + 1)
    return positie

def teruggekeerd(toetsen):
    eerste, tweede = toetsen
    if eerste not in tegengesteld or tweede not in tegengesteld:
        print('ERROR, geen geldige pijltoets')
    elif tegengesteld[eerste] == tweede:
        return True
    else:
        return False

def laatste_levende_positie(commandos):
    positie = (0, 0)
    aantal = 0
    for i in range(len(commandos)):
        if i > 0 and teruggekeerd([commandos[i - 1], commandos[i]]):
            break
        else:
            positie = beweeg(positie, commandos[i])
            aantal += 1
    return(aantal, positie[0], positie[1])

# Test
print(teruggekeerd(['^', 'v']))   # verwacht True
print(teruggekeerd(['>', 'v']))   # verwacht False
print(laatste_levende_positie(['>', '<', '^']))                  # verwacht (1, 1, 0)
print(laatste_levende_positie(['v', '>', 'v', '<', '^', '^']))   # verwacht (6, 0, 0)
print(laatste_levende_positie(['<', 'v', '<', '>', '<', '^']))   # verwacht (3, -2, -1)