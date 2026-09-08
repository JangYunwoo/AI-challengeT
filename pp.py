import heapq

def prim(graph, start):
    visited = [0]*len(graph)
    hq = []
    total_weight = 0

    visited[start] = 1

    for next_node, weight in graph[start]:
        heapq.heappush(hq, (weight, start, next_node))

    while hq:
        weight, start, next_node = heapq.heappop(hq)

        if visited[next_node] == 1:
            continue
        
        visited[next_node] = 1
        total_weight += weight

        for next_node, weight in graph[next_node]:
            if visited[next_node] == 0:
                heapq.heappush(hq, (weight, start, next_node))

    return total_weight

graph = {
    0: [(1, 1), (2, 4)],
    1: [(0, 1), (2, 2), (3, 6)],
    2: [(0, 4), (1, 2), (3, 3)],
    3: [(1, 6), (2, 3)]
}

print(prim(graph, 0))