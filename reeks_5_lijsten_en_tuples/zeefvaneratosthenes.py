def zeef(n):
    if n < 2:
        return []
    priem = [True] * (n + 1)
    priem[0] = False
    priem[1] = False

    m = 2
    while m * m <= n:
        if priem[m]:
            for veelvoud in range(m * m, n + 1, m):
                priem[veelvoud] = False
        m += 1
    return [i for i, p in enumerate(priem) if p]

# TESTEN
print(zeef(6))     # [2, 3, 5]
print(zeef(30))    # [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
print(zeef(100))   # 25 priemgetallen
print(zeef(2))     # [2]
print(zeef(1))     # []
print(zeef(0))     # []