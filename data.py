"""Village and boat data (Emon)."""

# name, (row, col), population, water level 0-10, hours since last relief
_V = [
    ("V1", (2, 3), 450, 7, 20), ("V2", (1, 12), 300, 5, 10),
    ("V3", (4, 17), 800, 9, 30), ("V4", (7, 7), 250, 3, 8),
    ("V5", (9, 14), 600, 6, 15), ("V6", (11, 2), 350, 8, 26),
    ("V7", (13, 10), 500, 4, 12), ("V8", (15, 18), 200, 10, 36),
    ("V9", (17, 5), 700, 5, 18), ("V10", (18, 13), 400, 2, 6),
]
VILLAGES = [
    {"name": n, "pos": p, "population": pop, "water": w, "hours": h}
    for n, p, pop, w, h in _V
]

BOATS = [
    {"name": "B1", "pos": (0, 0), "capacity": 500},
    {"name": "B2", "pos": (0, 0), "capacity": 400},
    {"name": "B3", "pos": (0, 0), "capacity": 300},
]