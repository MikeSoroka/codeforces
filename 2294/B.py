for _ in range(int(input())):
    n = int(input())
    p = map(int, input().split())

    indices = [0] * n
    for index, bananas in enumerate(p):
        indices[bananas - 1] = index

    curr = 0
    res = 0
    for i in range(n - 1, -1, -1):
        res += abs(curr - indices[i])
        curr = indices[i]

    print(res)