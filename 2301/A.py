for _ in range(int(input())):
    n = int(input())
    res = 0
    nums = sorted(list(map(int, input().split())), reverse=True)
    sums = set()
    for i in range(n):
        for j in range(i, n):
            sums.add(nums[i] + nums[j])

    for num in nums:
        if num in sums:
            res += 1

    print(res)

