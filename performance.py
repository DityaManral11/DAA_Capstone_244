
# Performance Testing of Algorithms

import time
import random
import csv
import matplotlib.pyplot as plt

from sorting import merge_sort_parcels
from knapsack import knapsack_01
from dijkstra import dijkstra
from tsp import nearest_neighbor_tsp


# Generate sample parcels for testing
def generate_parcels(size):

    parcels = []

    for i in range(size):

        parcel = {
            "id": f"P{i}",
            "destination": "A",
            "weight": random.randint(1, 10),
            "priority": random.randint(1, 5),
            "deadline": random.randint(1, 10),
            "value": random.randint(10, 100)
        }

        parcels.append(parcel)

    return parcels


# Generate a connected graph for testing
def generate_graph(size):

    graph = {}

    for i in range(size):
        graph[i] = {}

    for i in range(size):
        for j in range(i + 1, size):

            distance = random.randint(1, 20)

            graph[i][j] = distance
            graph[j][i] = distance

    return graph


# Main performance testing function
def run_performance_tests():

    sizes = [5, 10, 20, 40, 80]

    results = []

    for size in sizes:

        print(f"\nTesting with input size: {size}")

        # Generate parcels
        parcels = generate_parcels(size)

        # 1. Measure Merge Sort
        start = time.perf_counter()

        merge_sort_parcels(parcels)

        sorting_time = time.perf_counter() - start

        # 2. Measure Knapsack DP
        start = time.perf_counter()

        knapsack_01(parcels, 100)

        knapsack_time = time.perf_counter() - start

        # Generate graph
        graph = generate_graph(size)

        # 3. Measure Dijkstra
        start = time.perf_counter()

        distance_matrix = {}

        for node in graph:
            distances, previous = dijkstra(graph, node)
            distance_matrix[node] = distances

        dijkstra_time = time.perf_counter() - start

        # 4. Measure Nearest Neighbor TSP
        start = time.perf_counter()

        nearest_neighbor_tsp(distance_matrix, 0)

        tsp_time = time.perf_counter() - start

        # Store results
        results.append([
            size,
            sorting_time,
            knapsack_time,
            dijkstra_time,
            tsp_time
        ])

        print("Merge Sort Time:", sorting_time)
        print("Knapsack Time:", knapsack_time)
        print("Dijkstra Time:", dijkstra_time)
        print("TSP Time:", tsp_time)

    # Save results in CSV file
    with open("results/runtime_results.csv", "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Input Size",
            "Merge Sort",
            "Knapsack",
            "Dijkstra",
            "TSP"
        ])

        writer.writerows(results)

    # Create performance graph
    plt.figure(figsize=(10, 6))

    for column, label in [
        (1, "Merge Sort"),
        (2, "Knapsack DP"),
        (3, "Dijkstra"),
        (4, "Nearest Neighbor TSP")
    ]:

        plt.plot(
            sizes,
            [row[column] for row in results],
            marker="o",
            label=label
        )

    plt.xlabel("Input Size")
    plt.ylabel("Execution Time (Seconds)")
    plt.title("Algorithm Performance Comparison")

    plt.legend()
    plt.grid(True)

    plt.savefig("results/runtime_chart.png")

    plt.show()

    print("\nPerformance Testing Completed!")
    print("Results saved in results folder.")
