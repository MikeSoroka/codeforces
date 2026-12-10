from bisect import bisect_right

for _ in range(int(input())):
    n = int(input())
    nums = list(map(int, input().split()))

    prefsums = [nums[0]]
    for i in range(1, n):
        prefsums.append(prefsums[-1] + nums[i])
    for pref in prefsums:
        if pref < 0:
            print(-1)
            break
    else:
        if n.bit_count() == 1:
            size = n
        else:
            size = 1 << n.bit_length()

        fenwick = [[[], 0] for i in range(size + 1)]
        for i in range(1, size + 1):
            arr, perm = fenwick[i]
            if i <= n:
                pos = bisect_right(arr, prefsums[i - 1])
                perm += len(arr) - pos
                arr.insert(pos, prefsums[i - 1])
            fenwick[i][1] = perm

            parent = i + (i & -i)
            if parent > size:
                continue
            parr, pperm = fenwick[parent]
            pperm += perm
            res = []
            a = 0
            b = 0
            while a < len(parr) or b < len(arr):
                if a == len(parr):
                    res.append(arr[b])
                    b += 1
                    pperm += len(parr) - a
                elif b == len(arr) or parr[a] <= arr[b]:
                    res.append(parr[a])
                    a += 1
                else:
                    res.append(arr[b])
                    b += 1
                    pperm += len(parr) - a

            fenwick[parent] = [res, pperm]

        print(fenwick[size][1])