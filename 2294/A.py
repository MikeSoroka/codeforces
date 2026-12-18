for _ in range(int(input())):
    n = int(input())
    keys = map(int, input().split())
    
    best = float('inf')
    for key in keys:
        if key % 3 == 1 or key % 3 == 0:
            best = min(best, key)

    if best != float('inf'):
        print(best)
    else:
        print(-1)