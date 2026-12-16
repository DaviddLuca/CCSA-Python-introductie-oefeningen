def eerste(rooster):
    for r in range(len(rooster)):
        for k in range(len(rooster[0])):
            if rooster[r][k] == 1:
                return (r, k)

def opvolger(rooster, r, k):
    gezocht = rooster[r][k] + 1
    for i in range(r - 1, r + 2):
        for j in range(k - 1, k + 2):
            if 0 <= i < len(rooster) and 0 <= j < len(rooster[0]) and rooster[i][j] == gezocht:
                return (i, j)
    return (None, None)

def laatste(rooster):
    r, k = eerste(rooster)
    volgende = opvolger(rooster, r, k)

    while volgende != (None, None):
        r,k = volgende
        volgende = opvolger(rooster, r, k)
    return (r, k)

def hidato(rooster):
    r, k = laatste(rooster)
    aantal_cellen = len(rooster) * len(rooster[0])
    return rooster[r][k] == aantal_cellen

# TEST
a = [[5, 4, 11, 12], [6, 10, 3, 2], [7, 8, 9, 1]]
b = [[8, 14, 13, 12], [15, 1, 2, 11], [5, 3, 10, 16], [4, 6, 7, 9]]

print(eerste(a), laatste(a), hidato(a))   # (2, 3) (0, 3) True
print(eerste(b), laatste(b), hidato(b))   # (1, 1) (3, 2) False