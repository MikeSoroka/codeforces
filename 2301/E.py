from heapq import heappush, heappop

for _ in range(int(input())):
    n, m = map(int, input().split())
    stock = list(map(int, input().split()))
    adj = [[] for _ in range(n)]
    for _ in range(m):
        a, b = map(int, input().split())
        a -= 1
        b -= 1
        adj[a].append(b)
        adj[b].append(a)

    maxv = max(stock)
    pq = []
    for index, value in enumerate(stock):
        if value == maxv:
            pq.append((0, index))

    res = 0
    final = [0] * n
    while pq:
        dist, node = heappop(pq)
        if final[node]:
            continue
        final[node] = 1
        res = max(res, dist)

        for neig in adj[node]:
            heappush(pq, (max(dist + 1, maxv - stock[neig]), neig))

    print(res)


