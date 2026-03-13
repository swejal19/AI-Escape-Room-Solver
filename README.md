# AI Escape Room Solver

A full-stack web application that demonstrates Artificial Intelligence search techniques by solving an escape room puzzle automatically using the **A* Search Algorithm** with Manhattan Distance heuristic.

## Project Description

This project models the escape room as a state space search problem and uses A* search to find the optimal path from the start position to the exit. The AI agent must navigate through a grid-based maze while obeying certain rules such as collecting a key before opening a door.

## AI Concepts Used

### State Space Search

The escape room puzzle is represented as a state space where:
- **State**: (x_position, y_position, has_key)
- **Initial State**: Starting position of the agent with no key
- **Goal State**: Agent reaches the exit position

### Actions Available

The AI agent can perform four actions:
- Move Up
- Move Down
- Move Left
- Move Right

### Rules

1. The AI agent starts from position S
2. Must collect key K before passing through door D
3. Walls (#) cannot be crossed
4. Objective is to reach exit E

## A* Algorithm Explanation

A* (A-Star) is a best-first search algorithm that finds the shortest path using:

```
f(n) = g(n) + h(n)
```

Where:
- **g(n)**: The cost from the start node to the current node
- **h(n)**: The heuristic estimate from the current node to the goal
- **f(n)**: The total estimated cost of the path

### Algorithm Steps

1. Initialize the open list with the start state
2. Maintain a closed list of visited states
3. At each iteration, select the state with the lowest f(n) value
4. Expand the state and generate successors
5. For each successor:
   - Calculate g(n) (cost from start)
   - Calculate h(n) (heuristic to goal)
   - Calculate f(n) = g(n) + h(n)
6. Add to open list if not visited or found a better path
7. Repeat until goal is reached or no more states to explore

## Heuristic Function: Manhattan Distance

The Manhattan Distance is used as the admissible heuristic:

```
h(n) = |x_goal - x_current| + |y_goal - y_current|
```

This heuristic is:
- **Admissible**: Never overestimates the true cost
- **Consistent**: Satisfies the triangle inequality
- **Efficient**: Computes quickly for grid-based problems

## Project Structure

```
escape-room-ai/
├── backend/
│   ├── app.py         # Flask REST API
│   └── solver.py      # A* search algorithm implementation
├── frontend/
│   ├── index.html     # Main HTML file
│   ├── style.css      # Styling with CSS Grid
│   └── script.js      # Frontend logic and animation
└── README.md          # This file
```

## Grid Symbols

| Symbol | Description |
|--------|-------------|
| S | Start position |
| E | Exit |
| K | Key |
| D | Door |
| # | Wall (blocked cell) |
| . | Empty path |

## State Representation

Each state is represented as: `(x, y, has_key)`

Example: `(0, 0, false)` means:
- Agent at position (0, 0)
- Key has not been collected

## Setup Instructions

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd escape-room-ai/backend
   ```

2. Install Flask:
   ```bash
   pip install flask flask-cors
   ```

3. Run the Flask server:
   ```bash
   python app.py
   ```

   The API will be available at `http://localhost:5000`

### Frontend Setup

1. Open `frontend/index.html` in a web browser

   Or serve it using a local server:
   ```bash
   cd escape-room-ai/frontend
   python -m http.server 8000
   ```

   Then open `http://localhost:8000` in your browser

## API Endpoint

### POST /solve

Solve the escape room puzzle.

**Request:**
```json
{
  "grid": [
    ["S", ".", "K", "."],
    ["#", "#", ".", "D"],
    [".", ".", ".", "#"],
    [".", "#", ".", "E"]
  ]
}
```

**Response:**
```json
{
  "path": [
    [0, 0],
    [0, 1],
    [0, 2],
    [1, 2],
    [2, 2],
    [3, 2],
    [3, 3]
  ],
  "nodes_explored": 12,
  "success": true,
  "message": "Path found successfully"
}
```

## Features

- **Visual Grid Display**: CSS Grid-based layout showing the escape room
- **Step-by-step Animation**: 500ms delay between each move for visualization
- **Statistics Display**: Shows path length and nodes explored
- **Random Maze Generator**: Generate random escape room puzzles
- **Color-coded Elements**: Different colors for start, exit, key, door, walls

## Example

Given the grid:
```
S . K .
# # . D
. . . #
. # . E
```

The AI finds the optimal path:
1. Start at (0,0)
2. Move right to (0,1)
3. Collect key at (0,2)
4. Move down to (1,2)
5. Move down to (2,2)
6. Move right to (3,2) - now has key, can pass door
7. Move right to (3,3) - Exit!

Path: `[[0,0], [0,1], [0,2], [1,2], [2,2], [3,2], [3,3]]`

## Technologies

- **Frontend**: HTML, CSS, JavaScript
- **Backend**: Python, Flask
- **Algorithm**: A* Search with Manhattan Distance Heuristic

## License

This is an educational AI mini project.