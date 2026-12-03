def ggd(a, b):
    if a % b == 0:
        return b
    else:
        return ggd(b, a % b)

# TEST
print(ggd(14, 21))   # 7
print(ggd(21, 14))   # 7
print(ggd(10, 10))   # 10
print(ggd(7, 13))    # 1
print(ggd(48, 18))   # 6