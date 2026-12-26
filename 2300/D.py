MODULO = 998244353

for _ in range(int(input())):
    n, m = map(int, input().split())
    nums = list(map(int, input().split()))
    res = 1
    for i in range(n):
        res *= min(i + 1, m - nums[i] + 1) % MODULO
        res %= MODULO

    print(res)
