for _ in range(int(input())):
    n = int(input())
    res = 1
    for prime in (2, 3, 5, 7):
        if n % prime == 0:
            res = n // prime
            break

    if n % 6 == 1:
        if n >= 25:
            res = max(res, 2 + (n - 25) // 6)
    elif n % 6 == 5:
        if n >= 35:
            res = max(res, 3 + (n - 35) // 6)

    print(res)