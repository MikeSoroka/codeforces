for _ in range(int(input())):
    n, m = map(int, input().split())
    adj = [[] for i in range(2 * n)]
    undirected = [[] for i in range(n)]
    for _ in range(m):
        l, r, color = map(int, input().split())
        l -= 1
        r -= 1
        if color == 1:
            adj[l].append(r + n)
            adj[r].append(l + n)
        else:
            adj[l + n].append(r)
            adj[r + n].append(l)
        undirected[l].append(r)
        undirected[r].append(l)

    components = []
    visited = set()
    stack = []
    for i in range(n):
        if i in visited:
            continue
        component = set()
        stack = [i]
        while stack:
            node = stack.pop()
            if node in visited:
                continue
            component.add(node)
            visited.add(node)
            for neig in undirected[node]:
                if neig not in visited:
                    stack.append(neig)

        components.append(component)

    cur_child = [0] * (2 * n)
    status = [0] * (2 * n)
    def dfs(node):
        stack = [node]
        status[node] = 1
        while stack:
            last = stack[-1]

            if cur_child[last] < len(adj[last]):
                child = adj[last][cur_child[last]]
                cur_child[last] += 1

                if status[child] == 1:
                    return True
                if status[child] == 0:
                    status[child] = 1
                    stack.append(child)

            else:
                status[last] = 2
                stack.pop()

        return False

    res = 0
    for component in components:
        for i in component:
            if dfs(i) or dfs(i + n):
                res += 1
                break

    print(res)
