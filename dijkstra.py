graph = [
    [0,4,2,0,0],
    [4,0,1,5,0],
    [2,1,0,8,10],
    [0,5,8,0,2],
    [0,0,10,2,0]
]

n = len(graph)
dist = [float("inf")] * n
visited = [False] * n

start = 0
dist[start] = 0

for i in range(n):
    u = -1

    for j in range(n):
        if not visited[j]:
            if u == -1 or dist[j] < dist[u]:
                u = j

    if u == -1 or dist[u] == float("inf"):
        break

    visited[u] = True

    for v in range(n):
        if graph[u][v] > 0 and not visited[v]:
            new_dist = dist[u] + graph[u][v]

            if new_dist < dist[v]:
                dist[v] = new_dist

for i in range(n):
    print(start, "->", i, ":", dist[i])