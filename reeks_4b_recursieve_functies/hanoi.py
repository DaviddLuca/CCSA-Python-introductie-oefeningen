def hanoi(n):
    count = 0

    def verplaats(n, van, naar, via):
        nonlocal count
        if n == 0:
            return
        else:
            verplaats(n - 1, van, via, naar)
            print(f'Schijf {n} van {van} naar {naar}')
            count += 1
            verplaats(n - 1, via, naar, van)

    verplaats(n, "A", "C", "B")
    print(f'{count} stappen gedaan')

# TEST
hanoi(4)
hanoi(1)
hanoi(3)
hanoi(7)