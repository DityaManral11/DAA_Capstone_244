
# 0/1 Knapsack using Dynamic Programming

def knapsack_01(parcels, capacity):

    n = len(parcels)

    # Create DP table
    dp = [
        [0 for _ in range(capacity + 1)]
        for _ in range(n + 1)
    ]

    # Fill the DP table
    for i in range(1, n + 1):

        weight = parcels[i - 1]["weight"]
        value = parcels[i - 1]["value"]

        for current_capacity in range(capacity + 1):

            # Option 1: Do not select parcel
            dp[i][current_capacity] = dp[i - 1][current_capacity]

            # Option 2: Select parcel if it fits
            if weight <= current_capacity:

                include_value = (
                    value + dp[i - 1][current_capacity - weight]
                )

                dp[i][current_capacity] = max(
                    dp[i][current_capacity],
                    include_value
                )

    # Find selected parcels
    selected = []
    remaining_capacity = capacity

    for i in range(n, 0, -1):

        if dp[i][remaining_capacity] != dp[i - 1][remaining_capacity]:

            parcel = parcels[i - 1]
            selected.append(parcel)

            remaining_capacity -= parcel["weight"]

    selected.reverse()

    return selected, dp[n][capacity], dp
