
# Main File - Mini Courier Planner

from dataset import PARCELS, BOX_CAPACITY, WAREHOUSE, GRAPH
from sorting import merge_sort_parcels
from knapsack import knapsack_01
from dijkstra import dijkstra, reconstruct_path
from tsp import nearest_neighbor_tsp
from performance import run_performance_tests

from pathlib import Path


# Step 1: Sort parcels according to priority
print("\n========== MINI COURIER PLANNER ==========")

sorted_parcels = merge_sort_parcels(PARCELS)

print("\n1. SORTED PARCELS")
for parcel in sorted_parcels:
    print(
        parcel["id"],
        "Priority:", parcel["priority"],
        "Deadline:", parcel["deadline"]
    )


# Step 2: Select parcels using Knapsack DP
selected, max_value, dp_table = knapsack_01(
    sorted_parcels,
    BOX_CAPACITY
)

print("\n2. SELECTED PARCELS")

total_weight = 0

for parcel in selected:
    print(parcel["id"], "Weight:", parcel["weight"],
          "Value:", parcel["value"])
    total_weight += parcel["weight"]

print("Total Weight:", total_weight)
print("Box Capacity:", BOX_CAPACITY)
print("Maximum Value:", max_value)


# Step 3: Find unique delivery destinations
destinations = list(dict.fromkeys(
    parcel["destination"] for parcel in selected
))

print("\n3. DELIVERY DESTINATIONS")
print(destinations)


# Step 4: Calculate shortest distances using Dijkstra
distance_matrix = {}
previous_paths = {}

for source in destinations:

    distances, previous = dijkstra(GRAPH, source)

    distance_matrix[source] = {
        destination: distances[destination]
        for destination in destinations
    }

    previous_paths[source] = previous


# Show shortest paths from warehouse to destinations
warehouse_distances, warehouse_previous = dijkstra(
    GRAPH, WAREHOUSE
)

print("\n4. SHORTEST PATHS FROM WAREHOUSE")

for destination in destinations:

    path = reconstruct_path(
        warehouse_previous,
        WAREHOUSE,
        destination
    )

    print(
        WAREHOUSE, "to", destination,
        ":", " -> ".join(path),
        "| Distance:", warehouse_distances[destination]
    )


# Step 5: Generate delivery route using TSP
route, total_distance = nearest_neighbor_tsp(
    distance_matrix,
    destinations[0]
)

print("\n5. OPTIMIZED DELIVERY ROUTE")

print(" -> ".join(route))
print("Total Route Distance:", total_distance)


# Step 6: Show actual shortest paths between route stops
print("\n6. ROUTE DETAILS")

for i in range(len(route) - 1):

    source = route[i]
    destination = route[i + 1]

    path = reconstruct_path(
        previous_paths[source],
        source,
        destination
    )

    print(" -> ".join(path))


# Step 7: Run performance testing
print("\n7. PERFORMANCE TESTING")

Path("results").mkdir(exist_ok=True)

run_performance_tests()


print("\n========== PROJECT COMPLETED ==========")
