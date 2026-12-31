for _ in range(int(input())):
    n, m = map(int, input().split())
    boardn = list(map(int, input().split()))
    boardm = list(map(int, input().split()))

    if n > m:
        n, m = m, n
        boardn, boardm = boardm, boardn

    boardn = sorted(boardn, reverse=True)
    boardm = sorted(boardm, reverse=True)
    prefn = []
    for num in boardn:
        prefn.append(num + (0 if not prefn else prefn[-1]))
    prefm = []
    for num in boardm:
        prefm.append(num + (0 if not prefm else prefm[-1]))

    maxi = 0
    maxv = prefn[0] + prefm[0]
    for i in range(n):
        if prefn[i] + prefm[i] > maxv:
            maxv = prefn[i] + prefm[i]
            maxi = i

    res = 2 * maxv - min(boardn[maxi], boardm[maxi])

    if maxi < n - 1:
        res = max(res, 2 * maxv + boardn[maxi + 1])
    if maxi < m - 1:
        res = max(res, 2 * maxv + boardm[maxi + 1])

    print(res)



