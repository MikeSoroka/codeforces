for _ in range(int(input())):
    n, k = map(int, input().split())
    nums = list(map(int, input().split()))

    pos = max(nums, key=lambda x: x.bit_length() - 1).bit_length() - 1
    candidates = [nums[:]]
    while pos >= 0:
        next = []
        for candidate in candidates:
            groups = [[], []]
            for num in candidate:
                groups[(num >> pos) & 1].append(num)

            if len(groups[0]) >= k:
                next.append(groups[0])
            if len(groups[1]) >= k:
                next.append(groups[1])

        if len(next) > 0:
            candidates = next

        pos -= 1

    totalor = candidates[0][0]
    totaland = candidates[0][0]

    for i in range(1, len(candidates[0])):
        totalor = totalor | candidates[0][i]
        totaland = totaland & candidates[0][i]

    print(totalor - totaland)


