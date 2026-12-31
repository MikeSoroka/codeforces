for _ in range(int(input())):
    n, m = map(int, input().split())
    x, y = map(int, input().split())
    x -= 1
    y -= 1

    side = min(x, n - 1 - x, y, m - 1 - y)
    area = (2 * side + 1) ** 2
    leftover = n * m - area

    if leftover % 2 or side == 0:
        print("Alice")
    else:
        print("Bob")
        