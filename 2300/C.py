def update(index, val, mintree, maxtree, n):
    index += n - 1
    mintree[index] = index - n + 1, val
    maxtree[index] = index - n + 1, val

    while index:
        index = (index - 1) // 2
        mintree[index] = min(mintree[2 * index + 1], mintree[2 * index + 2], key=lambda pair: pair[1])
        maxtree[index] = max(maxtree[2 * index + 1], maxtree[2 * index + 2], key=lambda pair: pair[1])

for _ in range(int(input())):
    n, q = map(int, input().split())
    nums = list(map(int, input().split()))
    mins = [()] * (2 * n)
    for i in range(n):
        mins[n + i - 1] = (i, nums[i])
    maxs = mins[:]

    for i in range(n - 2, -1, -1):
        mins[i] = min(mins[2 * i + 1], mins[2 * i + 2], key=lambda pair: pair[1])
        maxs[i] = max(maxs[2 * i + 1], maxs[2 * i + 2], key=lambda pair: pair[1])

    for _ in range(q):
        query = list(map(int, input().split()))
        if query[0] == 1:
            update(query[1] - 1, query[2], mins, maxs, n)
            nums[query[1] - 1] = query[2]
        else:
            x = query[1]
            minind, minval = mins[0]
            maxind, maxval = maxs[0]
            if minval > x or maxval < x:
                print(-1)
            else:
                while abs(minind - maxind) > 1:
                    mid = (minind + maxind) // 2
                    if nums[mid] >= x:
                        maxind = mid
                    else:
                        minind = mid

                print(min(minind, maxind) + 1)


