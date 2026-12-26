for _ in range(int(input())):
    n = int(input())
    colors = input()

    i = 0
    res = 0

    while i < n:
        if colors[i] == "R":
            res += 1
            if i < n - 1 and colors[i + 1] == "R":
                i += 2
            else:
                i += 1
        else:
            i += 1

    print(n - res)