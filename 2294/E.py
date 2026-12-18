for _ in range(int(input())):
    counts = []
    toind = {}
    adj = []
    for _ in range(int(input())):
        i, j = map(int, input().split())
        if (i, j) in toind:
            counts[toind[(i, j)]] += 1
        else:
            toind[(i, j)] = len(counts)
            counts.append(1)

    n = len(counts)

    visited = set()