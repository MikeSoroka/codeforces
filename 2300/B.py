for _ in range(int(input())):
    n, m, l1, r1, l2, r2 = map(int, input().split())
    p1 = "Fish"
    p2 = "Cat"

    if n < l1 + 1:
        print(p2)
    elif l1 > l2:
        print(p2)
    elif l1 < l2:
        print(p1)
    else:
        if n - l1 <= m:
            print(p2)
        else:
            print(p1)
