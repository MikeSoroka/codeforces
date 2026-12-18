from collections import deque

for _ in range(int(input())):
    INF = float("inf")

    n, m, S = map(int, input().split())
    S -= 1
    adj = [set() for i in range(n)]

    heights = list(map(int, input().split()))
    for i in range(m):
        start, end = map(int, input().split())
        start -= 1
        end -= 1
        if heights[start] < heights[end]:
            start, end = end, start

        adj[start].add(end)
        if heights[start] == heights[end]:
            adj[end].add(start)

    newadj = [[] for i in range(n)]
    for u in range(n):
        for v in adj[u]:
            for k in adj[v]:
                if heights[k] - heights[u] <= heights[u] - heights[v]:
                    newadj[u].append(k)


    for i in range(n):
        for neig in newadj[i]:
            adj[i].add(neig)

    res = [INF] * n
    res[S] = 0
    q = deque([S])

    while q:
        curr = q.pop()
        for neig in adj[curr]:
            if res[neig] == INF:
                res[neig] = res[curr] + 1
                q.appendleft(neig)

    for i in range(n):
        if res[i] == INF:
            res[i] = "-1"
        else:
            res[i] = str(res[i])

    print(" ".join(res))









