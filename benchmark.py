# Test the algorithms with small and large inputs and record runtime.
import random
import time
import matplotlib.pyplot as plt
from courier import merge_sort, knapsack, dijkstra, nearest_neighbor

def make_graph(nodes):
    graph = {i: [] for i in range(nodes)}
    for i in range(1, nodes):                       # chain keeps it connected
        d = random.randint(1, 20)
        graph[i - 1].append((i, d))
        graph[i].append((i - 1, d))
    for _ in range(nodes):                          # extra roads
        a = random.randint(0, nodes - 1)
        b = random.randint(0, nodes - 1)
        d = random.randint(1, 20)
        graph[a].append((b, d))
        graph[b].append((a, d))
    return graph

random.seed(1)
sizes = [10, 50, 100, 200, 400]      # number of parcels
times = {"sort": [], "knapsack": [], "dijkstra": [], "tsp": []}

for n in sizes:
    nodes = n // 2 + 5
    parcels = [[i, random.randint(1, 20), random.randint(1, 10),
                random.randint(1, 48), random.randint(1, nodes - 1)] for i in range(n)]
    graph = make_graph(nodes)

    t = time.time(); sorted_parcels = merge_sort(parcels)
    times["sort"].append((time.time() - t) * 1000)

    t = time.time(); chosen, best, table = knapsack(sorted_parcels, 100)
    times["knapsack"].append((time.time() - t) * 1000)

    t = time.time(); dijkstra(graph, 0)
    times["dijkstra"].append((time.time() - t) * 1000)

    stops = list({p[4] for p in chosen})
    t = time.time(); route, length = nearest_neighbor(graph, 0, stops)
    times["tsp"].append((time.time() - t) * 1000)

    # simple correctness checks
    assert sum(p[1] for p in chosen) <= 100
    assert [p[3] for p in sorted_parcels] == sorted(p[3] for p in parcels)
    print(n, "parcels | sort %.2f | knapsack %.2f | dijkstra %.2f | tsp %.2f ms" % (
        times["sort"][-1], times["knapsack"][-1], times["dijkstra"][-1], times["tsp"][-1]))

print("All checks passed")
for name in times:
    plt.plot(sizes, times[name], marker="o", label=name)
plt.xlabel("Number of parcels")
plt.ylabel("Time (ms)")
plt.legend()
plt.savefig("runtime_chart.png")
