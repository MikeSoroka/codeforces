def check(nums):
    while len(nums) > 1:
        next = []
        for i in range(len(nums) // 2):
            if abs(nums[2 * i] - nums[2 * i + 1]) > 1:
                return False
            next.append(min(nums[2 * i], nums[2 * i + 1]) // 2)

        nums = next[:]
    return True

for _ in range(int(input())):
    n = int(input())
    nums = list(map(int, input().split()))

    print("yes" if check(nums) else "no")
