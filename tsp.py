
# Travelling Salesman Problem
# Nearest Neighbor Algorithm

def nearest_neighbor_tsp(distance_matrix, start):

    # Store all locations
    unvisited = set(distance_matrix.keys())

    # Starting location
    unvisited.discard(start)

    route = [start]

    total_distance = 0

    current = start

    # Visit nearest unvisited location
    while unvisited:

        next_node = min(
            unvisited,
            key=lambda node: distance_matrix[current][node]
        )

        distance = distance_matrix[current][next_node]

        if distance == float("inf"):
            raise ValueError(
                f"No route from {current} to {next_node}"
            )

        total_distance += distance

        route.append(next_node)

        unvisited.remove(next_node)

        current = next_node

    # Return to warehouse
    if len(route) > 1:

        total_distance += distance_matrix[current][start]

        route.append(start)

    return route, total_distance
