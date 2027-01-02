"""Movement rules for the Flood Relief Boat Planner."""

SIZE = 20 

# Cell types
WATER = 0    # normal water
CURRENT = 1  # strong current
BLOCKED = 2  # boat cannot enter


def create_map():
    """Return a map that is all normal water."""
    return [[WATER] * SIZE for _ in range(SIZE)]


def set_cell(grid, row, col, cell_type):
    """Change one cell, for example when the water level changes."""
    grid[row][col] = cell_type


if __name__ == "__main__":
    grid = create_map()
    set_cell(grid, 0, 1, CURRENT)
    set_cell(grid, 1, 0, BLOCKED)
    for row in grid[:3]:
        print(row[:5])