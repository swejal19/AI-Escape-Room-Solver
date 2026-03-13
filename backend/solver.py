"""
A* Search Algorithm for Escape Room Solver
Uses Manhattan Distance as the heuristic function
"""

import heapq
from typing import List, Tuple, Dict, Set, Optional


class State:
    """Represents a state in the escape room problem"""
    def __init__(self, x: int, y: int, has_key: bool):
        self.x = x
        self.y = y
        self.has_key = has_key

    def __hash__(self):
        return hash((self.x, self.y, self.has_key))

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y and self.has_key == other.has_key

    def __lt__(self, other):
        # For heapq to work properly with custom objects
        return (self.x, self.y, self.has_key) < (other.x, other.y, other.has_key)

    def __repr__(self):
        return f"({self.x},{self.y},{self.has_key})"


def parse_grid(grid: List[List[str]]) -> Tuple[int, int, int, int, int, int]:
    """
    Parse the grid to find start, key, door, and exit positions
    Returns: (start_x, start_y, key_x, key_y, door_x, door_y, exit_x, exit_y)
    """
    start = key = door = exit_pos = None

    for i in range(len(grid)):
        for j in range(len(grid[0])):
            cell = grid[i][j]
            if cell == 'S':
                start = (i, j)
            elif cell == 'K':
                key = (i, j)
            elif cell == 'D':
                door = (i, j)
            elif cell == 'E':
                exit_pos = (i, j)

    if start is None:
        raise ValueError("Start position 'S' not found in grid")
    if exit_pos is None:
        raise ValueError("Exit position 'E' not found in grid")

    return start[0], start[1], key[0] if key else -1, key[1] if key else -1, \
           door[0] if door else -1, door[1] if door else -1, exit_pos[0], exit_pos[1]


def manhattan_distance(x1: int, y1: int, x2: int, y2: int) -> int:
    """Calculate Manhattan distance between two points"""
    return abs(x2 - x1) + abs(y2 - y1)


def is_valid_move(grid: List[List[str]], x: int, y: int, has_key: bool) -> bool:
    """Check if the move is valid"""
    rows = len(grid)
    cols = len(grid[0])

    # Check bounds
    if x < 0 or x >= rows or y < 0 or y >= cols:
        return False

    cell = grid[x][y]

    # Cannot move into walls
    if cell == '#':
        return False

    # Cannot move into door unless key is collected
    if cell == 'D' and not has_key:
        return False

    return True


def get_next_states(grid: List[List[str]], state: State, door_pos: Tuple[int, int]) -> List[State]:
    """Get all valid next states from current state"""
    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # Up, Down, Left, Right
    next_states = []

    for dx, dy in moves:
        new_x = state.x + dx
        new_y = state.y + dy

        if is_valid_move(grid, new_x, new_y, state.has_key):
            new_has_key = state.has_key

            # Check if we picked up the key
            if grid[new_x][new_y] == 'K':
                new_has_key = True

            next_states.append(State(new_x, new_y, new_has_key))

    return next_states


def astar_search(grid: List[List[str]]) -> Tuple[List[List[int]], int]:
    """
    A* search algorithm to find optimal path from start to exit

    Returns:
        - List of coordinates representing the path
        - Number of nodes explored
    """
    rows = len(grid)
    cols = len(grid[0])

    # Parse grid elements
    start_x, start_y, key_x, key_y, door_x, door_y, exit_x, exit_y = parse_grid(grid)

    door_pos = (door_x, door_y) if door_x >= 0 else None

    # Initialize start state
    start_state = State(start_x, start_y, False)

    # Check if start already has key (for custom grids)
    if key_x >= 0 and start_x == key_x and start_y == key_y:
        start_state = State(start_x, start_y, True)

    # Priority queue: (f_score, counter, state)
    # counter is used to break ties fairly
    counter = 0
    open_list = []
    heapq.heappush(open_list, (0, counter, start_state))

    # Dictionaries to track g_scores and parents
    g_score: Dict[State, float] = {start_state: 0}
    parent: Dict[State, State] = {}

    # Track visited states (for closed list)
    visited: Set[State] = set()

    # Track number of nodes explored
    nodes_explored = 0

    while open_list:
        # Get the state with lowest f_score
        f_current, _, current = heapq.heappop(open_list)

        # Check if we reached the goal
        if current.x == exit_x and current.y == exit_y:
            # Reconstruct path
            path = []
            state = current
            while state in parent:
                path.append([state.x, state.y])
                state = parent[state]
            path.append([start_x, start_y])
            path.reverse()
            return path, nodes_explored

        # Skip if already visited
        if current in visited:
            continue

        visited.add(current)
        nodes_explored += 1

        # Explore neighbors
        next_states = get_next_states(grid, current, door_pos)

        for next_state in next_states:
            if next_state in visited:
                continue

            # Calculate g_score (cost from start to this state)
            tentative_g = g_score[current] + 1

            # If this path is better than any previous one
            if next_state not in g_score or tentative_g < g_score[next_state]:
                # Update parent and g_score
                parent[next_state] = current
                g_score[next_state] = tentative_g

                # Calculate f_score = g_score + heuristic
                # Heuristic: Manhattan distance to exit (ignoring key/door state for simplicity)
                h = manhattan_distance(next_state.x, next_state.y, exit_x, exit_y)
                f = tentative_g + h

                counter += 1
                heapq.heappush(open_list, (f, counter, next_state))

    # No path found
    return [], nodes_explored


def solve_escape_room(grid: List[List[str]]) -> dict:
    """
    Main function to solve the escape room puzzle

    Returns:
        - path: List of [x, y] coordinates
        - nodes_explored: Number of nodes explored by A*
        - success: Boolean indicating if path was found
    """
    try:
        path, nodes_explored = astar_search(grid)

        if not path:
            return {
                "path": [],
                "nodes_explored": nodes_explored,
                "success": False,
                "message": "No path found to exit"
            }

        return {
            "path": path,
            "nodes_explored": nodes_explored,
            "success": True,
            "message": "Path found successfully"
        }

    except Exception as e:
        return {
            "path": [],
            "nodes_explored": 0,
            "success": False,
            "message": str(e)
        }


if __name__ == "__main__":
    # Test with example grid
    test_grid = [
        ["S", ".", "K", "."],
        ["#", "#", ".", "D"],
        [".", ".", ".", "#"],
        [".", "#", ".", "E"]
    ]

    result = solve_escape_room(test_grid)
    print("Path:", result["path"])
    print("Nodes explored:", result["nodes_explored"])
    print("Success:", result["success"])