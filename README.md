# Mini Courier Planner

## 1. Project Overview

Mini Courier Planner is a Python-based project designed to help courier services manage parcel selection and delivery route planning efficiently.

The system uses different Design and Analysis of Algorithms (DAA) techniques to prioritize parcels, select packages according to box capacity, calculate shortest delivery paths, and generate an optimized delivery route.

The main aim of this project is to improve delivery planning while reducing transportation distance and making efficient use of available package capacity.

## 2. Objectives

- To prioritize parcels using Merge Sort.
- To select valuable parcels within a fixed box capacity using 0/1 Knapsack Dynamic Programming.
- To calculate the shortest paths from the warehouse using Dijkstra's Algorithm.
- To generate an optimized delivery route using the Nearest Neighbor TSP Approximation.
- To analyze the performance of algorithms for different input sizes.

## 3. Algorithms Used

### 3.1 Merge Sort
Merge Sort is used to arrange parcels according to priority in descending order. If two parcels have the same priority, the parcel with the earlier deadline is given preference.

**Time Complexity:** O(n log n)

### 3.2 0/1 Knapsack Dynamic Programming
The Knapsack algorithm selects parcels that provide maximum total value without exceeding the available box capacity.

Each parcel is either selected completely or not selected.

**Time Complexity:** O(n × W)

### 3.3 Dijkstra's Algorithm
Dijkstra's Algorithm calculates the shortest distance from the warehouse to different delivery locations using a weighted graph.

**Time Complexity:** O((V + E) log V) using a priority queue and adjacency list.

### 3.4 Travelling Salesperson Problem (TSP) Approximation
The Nearest Neighbor approach is used to generate a delivery route by selecting the nearest unvisited destination at each step.

It provides a practical approximate route but does not guarantee the globally shortest possible route.

**Time Complexity:** O(V²)

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Heapq | Priority queue for Dijkstra |
| Random | Generate test datasets |
| Time | Measure execution time |
| CSV | Store performance results |
| Matplotlib | Generate performance graphs |

## 5. Project Structure

```text
Mini_Courier_Planner/
│
├── dataset.py
├── sorting.py
├── knapsack.py
├── dijkstra.py
├── tsp.py
├── performance.py
├── main.py
├── README.md
│
├── results/
│   ├── runtime_chart.png
│   └── runtime_results.csv
│
└── screenshots/
    ├── 01_project_structure.png
    ├── 02_sorted_parcels.png
    ├── 03_knapsack_output.png
    ├── 04_delivery_destinations_paths.png
    ├── 05_algorithm_performance.png
    └── 06_performance_data.png
```

## 6. Installation and Execution

### Step 1: Install Python

Make sure Python is installed on your system.

### Step 2: Install Required Library

Open the terminal and execute:

```bash
pip install matplotlib
```

### Step 3: Run the Project

Navigate to the project folder and execute:

```bash
python main.py
```

## 7. Expected Output

The program displays the following results:

1. Sorted Parcels
2. Selected Parcels using Knapsack
3. Delivery Destinations
4. Shortest Paths from Warehouse
5. Optimized Delivery Route
6. Route Details
7. Performance Testing Results

### Sample Project Results

- Total Selected Parcels: 4
- Total Weight: 12
- Box Capacity: 12
- Maximum Value: 315
- Optimized Delivery Route: A → B → C → D → A
- Total Route Distance: 12

## 8. Performance Analysis

The project tests algorithm performance using different input sizes:

- 5
- 10
- 20
- 40
- 80

Execution time is measured for Merge Sort, Knapsack, Dijkstra, and TSP algorithms using Python's `time.perf_counter()`.

The results are stored in a CSV file named `runtime_results.csv`, and a graphical comparison is generated as `runtime_chart.png`.

## 9. Conclusion

The Mini Courier Planner demonstrates how different algorithmic techniques can be integrated to solve a real-world courier delivery planning problem.

Merge Sort helps prioritize parcels, Knapsack Dynamic Programming selects valuable parcels within capacity, Dijkstra calculates shortest paths, and the Nearest Neighbor approach generates an approximate delivery route.

The project also evaluates algorithm performance for different input sizes, helping understand their efficiency and practical applications.

## 10. Future Scope

- Integration with real-world map services.
- Support for multiple delivery vehicles.
- Real-time traffic-based route planning.
- A graphical user interface for easier interaction.
- Support for larger datasets and more delivery locations.

## 11. Project Type

**Subject:** Design and Analysis of Algorithms (DAA)

**Project Name:** Mini Courier Planner

**Programming Language:** Python