for _ in range(int(input())):
    n, x = map(int, input().split())
    nums = list(map(int, input().split()))
    ops = []

    for index, num in enumerate(nums):
        if index == 0 or num >= nums[index - 1]:
            ops.append("-")
            continue
        elif (num + x < num * x) and num + x >= nums[index - 1]:
            ops.append("+")
            nums[index] = num + x
        elif num * x >= nums[index - 1]:
            ops.append("*")
            nums[index] = num * x
        elif (num + x >= num * x) and num + x >= nums[index - 1]:
            ops.append("+")
            nums[index] = num + x
        else:
            print(-1)
            break
    else:
        print(''.join(ops))
