# Phase 2: sorting
def merge_sort(parcels):
    if len(parcels) <= 1:
        return parcels
    mid = len(parcels) // 2
    left = merge_sort(parcels[:mid])
    right = merge_sort(parcels[mid:])
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if left[i][3] <= right[j][3]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result += left[i:]
    result += right[j:]
    return result


# Phase 2: knapsack (dynamic programming)
def knapsack(parcels, capacity):
    n = len(parcels)
    table = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        weight = parcels[i - 1][1]
        priority = parcels[i - 1][2]
        for w in range(capacity + 1):
            table[i][w] = table[i - 1][w]            # skip this parcel
            if weight <= w:                          # or take it
                take = table[i - 1][w - weight] + priority
                if take > table[i][w]:
                    table[i][w] = take
    chosen = []
    w = capacity
    for i in range(n, 0, -1):
        if table[i][w] != table[i - 1][w]:
            chosen.append(parcels[i - 1])
            w -= parcels[i - 1][1]
    return chosen, table[n][capacity], table


# Phase 3: Dijkstra
def dijkstra(graph, start):
    dist = {}
    for node in graph:
        dist[node] = 999999
    dist[start] = 0
    visited = set()
    while len(visited) < len(graph):
        current = None
        for node in graph:
            if node not in visited:
                if current is None or dist[node] < dist[current]:
                    current = node
        visited.add(current)
        for neighbour, d in graph[current]:
            if dist[current] + d < dist[neighbour]:
                dist[neighbour] = dist[current] + d
    return dist


# Phase 3: nearest neighbour TSP
def nearest_neighbor(graph, depot, stops):
    route = [depot]
    total = 0
    current = depot
    remaining = list(stops)
    while len(remaining) > 0:
        dist = dijkstra(graph, current)
        nearest = remaining[0]
        for s in remaining:
            if dist[s] < dist[nearest]:
                nearest = s
        total += dist[nearest]
        route.append(nearest)
        remaining.remove(nearest)
        current = nearest
    total += dijkstra(graph, current)[depot]   # go back to depot
    route.append(depot)
    return route, total


# Demo
if __name__ == "__main__":
    # [id, weight, priority, deadline, destination]
    parcels = [[1, 12, 8, 6, 3], [2, 8, 5, 24, 5], [3, 15, 9, 4, 2],
               [4, 6, 3, 12, 7], [5, 10, 7, 4, 6], [6, 5, 2, 30, 4],
               [7, 9, 6, 12, 1], [8, 14, 4, 48, 5]]
    graph = {0: [(1, 11), (3, 3), (6, 8)],
             1: [(0, 11), (2, 5), (7, 19)],
             2: [(1, 5), (3, 13)],
             3: [(0, 3), (2, 13), (4, 2), (6, 3)],
             4: [(3, 2), (5, 2), (0, 19)],
             5: [(4, 2), (6, 18)],
             6: [(0, 8), (3, 3), (5, 18), (7, 4)],
             7: [(1, 19), (6, 4)]}
    capacity = 30

    print("Sorted by deadline:")
    sorted_parcels = merge_sort(parcels)
    for p in sorted_parcels:
        print(p)

    chosen, best, table = knapsack(sorted_parcels, capacity)
    print("\nDP table:")
    for row in table:
        print(row)
    print("\nChosen parcels:", [p[0] for p in chosen])
    print("Total priority:", best)

    print("\nShortest distances from depot 0:", dijkstra(graph, 0))

    stops = []
    for p in chosen:
        if p[4] not in stops:
            stops.append(p[4])
    route, length = nearest_neighbor(graph, 0, stops)
    print("\nRoute:", route)
    print("Route length:", length)
