def iszigzag(reeks):
    for i in range(1, len(reeks)):
        if i % 2 == 0:
            if reeks[i] < reeks[i - 1]:
                return False
        else:
            if reeks[i] > reeks[i - 1]:
                return False
    return True

def zigzag_traag(reeks):
    reeks.sort()

    for i in range(0, len(reeks)-1, 2):
        reeks[i], reeks[i + 1] = reeks[i + 1], reeks[i]

def zigzag_snel(reeks):
    for i in range(0, len(reeks), 2):
        if i > 0 and reeks[i] < reeks[i - 1]:
            reeks[i], reeks[i - 1] = reeks[i - 1], reeks[i]
        if i + 1 < len(reeks) and reeks[i] < reeks[i + 1]:
            reeks[i], reeks[i + 1] = reeks[i + 1], reeks[i]

# Test
assert iszigzag((5, 5, 5))
assert not iszigzag([5, 3, 4, 4, 2])

for functie in (zigzag_traag, zigzag_snel):
    for reeks in ([], [7], [3, 1, 2], [-5, -1, -3]):
        functie(reeks)
        print(functie.__name__, reeks, iszigzag(reeks))

print("Alles juist! 🎉")