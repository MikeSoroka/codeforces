from collections import deque

for _ in range(int(input())):
    n = int(input())
    dirs = input()
    res = 0
    last = ""

    moves = {"L": 0, "R": 0, "U": 0, "D": 0}
    for dir in dirs:
        moves[dir] += 1
        match dir:
            case "L":
                moves["U"] = 0
                moves["D"] = 0

                if last == "R":
                    res += moves["L"] + moves["R"] - 1
            case "R":
                moves["U"] = 0
                moves["D"] = 0

                if last == "L":
                    res += moves["L"] + moves["R"] - 1
            case "U":
                moves["L"] = 0
                moves["R"] = 0

                if last == "D":
                    res += moves["U"] + moves["D"] - 1
            case "D":
                moves["L"] = 0
                moves["R"] = 0

                if last == "U":
                    res += moves["U"] + moves["D"] - 1

        last = dir




    print(res)



