# Courier Planner

### Phase 1 - Design
- Parcel = [id, weight, priority, deadline, destination]. Node 0 is the depot.
- Graph = dictionary of lists: {node: [(neighbour, distance)]}.
- Flow: sort parcels -> knapsack picks parcels for the trip -> take their destinations -> Dijkstra gives distances -> nearest neighbour makes the route.

| Step | Algorithm | Why | Time |
|---|---|---|---|
| Sort | Merge sort | Always O(n log n) | O(n log n) |
| Pick parcels | 0/1 knapsack DP | Parcel is taken whole or not; maximise priority within capacity | O(n x W) |
| Shortest path | Dijkstra | Distances are not negative | O(V^2) |
| Route | Nearest neighbour | TSP is NP-hard, so use a quick approximation | O(k x V^2) |

![Flowchart](images/flowchart.png)

### Phase 2 - Sorting and Packing
Parcels sorted by deadline (earliest first). The DP table is filled with
`table[i][w] = max(table[i-1][w], table[i-1][w - weight] + priority)`.
Demo (capacity 30 kg): parcels 2, 1, 5 chosen, total priority 20. See `main_output.txt`.

![Phase 2 Output](images/phase2.png)

### Phase 3 - Route
Dijkstra from depot 0 gives all shortest distances. Nearest neighbour over stops 3, 5, 6 gives route 0 -> 3 -> 6 -> 5 -> 0, length 20.

![Phase 3 Output](images/phase3.png)

### Phase 4 - Testing
Sizes 10 to 400 parcels, fixed random seed, runtime in ms
(see benchmark_output.txt, runtime_chart.png).

| Parcels | Sort | Knapsack | Dijkstra | TSP |
|---|---|---|---|---|
| 10  | 0.03 | 0.18 | 0.04 | 0.13 |
| 50  | 0.12 | 0.77 | 0.11 | 1.68 |
| 100 | 0.21 | 1.48 | 0.31 | 6.19 |
| 200 | 0.45 | 3.36 | 1.15 | 39.00 |
| 400 | 1.41 | 9.01 | 4.97 | 170.54 |

Correctness checks: total weight <= capacity, parcels in deadline order. All passed.

Optimization: my first Dijkstra kept visited nodes in a list, so each
"node not in visited" check scanned the whole list. Using a set made it
O(1). At 400 parcels Dijkstra went from 66.57 ms to 4.97 ms and TSP from
1967.64 ms to 170.54 ms (about 13x and 11x faster).

Observations: sort and knapsack grow gently. TSP is the bottleneck because
it runs Dijkstra once per stop.

Future improvements: heap-based Dijkstra, 2-opt on the route, one-row knapsack.

![Phase 4 Output](images/phase4.png)

### Phase 5 - Result
The system sorted 8 parcels, chose the best 30 kg load (priority 20) and found a route of length 20. Nearest neighbour is not always optimal but is fast.
Limitations: one van, one trip, random test data.
