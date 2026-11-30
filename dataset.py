
# Mini Courier Planner - Dataset

# Parcel Information
PARCELS = [
    {
        "id": "P1",
        "destination": "A",
        "weight": 4,
        "priority": 5,
        "deadline": 2,
        "value": 90
    },
    {
        "id": "P2",
        "destination": "B",
        "weight": 3,
        "priority": 4,
        "deadline": 1,
        "value": 70
    },
    {
        "id": "P3",
        "destination": "C",
        "weight": 5,
        "priority": 3,
        "deadline": 4,
        "value": 60
    },
    {
        "id": "P4",
        "destination": "D",
        "weight": 2,
        "priority": 5,
        "deadline": 3,
        "value": 80
    },
    {
        "id": "P5",
        "destination": "A",
        "weight": 6,
        "priority": 2,
        "deadline": 5,
        "value": 50
    },
    {
        "id": "P6",
        "destination": "C",
        "weight": 3,
        "priority": 4,
        "deadline": 2,
        "value": 75
    }
]

# Maximum box capacity
BOX_CAPACITY = 12

# Starting point of delivery
WAREHOUSE = "W"

# Delivery location graph
GRAPH = {
    "W": {"A": 4, "B": 2, "C": 7},
    "A": {"W": 4, "B": 1, "C": 3, "D": 6},
    "B": {"W": 2, "A": 1, "C": 5, "D": 8},
    "C": {"W": 7, "A": 3, "B": 5, "D": 2},
    "D": {"A": 6, "B": 8, "C": 2}
}
