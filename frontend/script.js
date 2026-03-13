
// Default grid (example from requirements)
const defaultGrid = [
    ["S", ".", "K", "."],
    ["#", "#", ".", "D"],
    [".", ".", ".", "#"],
    [".", "#", ".", "E"]
];

let currentGrid = [];
let isAnimating = false;

// DOM Elements
const gridElement = document.getElementById('grid');
const solveBtn = document.getElementById('solveBtn');
const resetBtn = document.getElementById('resetBtn');
const randomBtn = document.getElementById('randomBtn');
const statusElement = document.getElementById('status');
const pathLengthElement = document.getElementById('pathLength');
const nodesExploredElement = document.getElementById('nodesExplored');

// Cell symbols mapping
const cellSymbols = {
    'S': 'S',
    'E': 'E',
    'K': 'K',
    'D': 'D',
    '#': '#',
    '.': '.'
};

// Initialize on page load
document.addEventListener('DOMContentLoaded', () => {
    loadGrid(defaultGrid);
    setupEventListeners();
});

// Setup event listeners
function setupEventListeners() {
    solveBtn.addEventListener('click', solveEscapeRoom);
    resetBtn.addEventListener('click', resetGrid);
    randomBtn.addEventListener('click', generateRandomMaze);
}

// Load and render grid
function loadGrid(grid) {
    currentGrid = JSON.parse(JSON.stringify(grid)); // Deep copy
    renderGrid();
    resetStats();
}

// Render grid to DOM
function renderGrid() {
    gridElement.innerHTML = '';
    const rows = currentGrid.length;
    const cols = currentGrid[0].length;

    // Set grid CSS properties
    gridElement.style.gridTemplateColumns = `repeat(${cols}, 1fr)`;
    gridElement.style.gridTemplateRows = `repeat(${rows}, 1fr)`;

    // Create cells
    for (let i = 0; i < rows; i++) {
        for (let j = 0; j < cols; j++) {
            const cell = document.createElement('div');
            cell.className = `cell ${getCellType(currentGrid[i][j])}`;
            cell.dataset.row = i;
            cell.dataset.col = j;
            cell.textContent = cellSymbols[currentGrid[i][j]] || currentGrid[i][j];
            gridElement.appendChild(cell);
        }
    }
}

// Get cell CSS class based on cell type
function getCellType(symbol) {
    switch (symbol) {
        case 'S': return 'start';
        case 'E': return 'exit';
        case 'K': return 'key';
        case 'D': return 'door';
        case '#': return 'wall';
        default: return 'empty';
    }
}

// Reset statistics display
function resetStats() {
    statusElement.textContent = 'Ready';
    statusElement.style.color = '#00d4ff';
    pathLengthElement.textContent = '-';
    nodesExploredElement.textContent = '-';
}

// Solve escape room
async function solveEscapeRoom() {
    if (isAnimating) return;

    isAnimating = true;
    solveBtn.disabled = true;
    statusElement.textContent = 'Solving...';
    statusElement.style.color = '#ffd700';

    try {
        const response = await fetch('http://localhost:5000/solve', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                grid: currentGrid
            })
        });

        const result = await response.json();

        if (result.success) {
            statusElement.textContent = 'Solved!';
            statusElement.style.color = '#00ff88';
            pathLengthElement.textContent = result.path.length;
            nodesExploredElement.textContent = result.nodes_explored;

            // Animate the path
            await animatePath(result.path);
        } else {
            statusElement.textContent = result.message || 'No solution found';
            statusElement.style.color = '#ff6b6b';
        }
    } catch (error) {
        console.error('Error:', error);
        statusElement.textContent = 'Error connecting to server';
        statusElement.style.color = '#ff6b6b';
    } finally {
        isAnimating = false;
        solveBtn.disabled = false;
    }
}

// Animate the path step by step
async function animatePath(path) {
    // Clear previous agent positions
    const cells = gridElement.querySelectorAll('.cell');
    cells.forEach(cell => {
        cell.classList.remove('agent', 'path');
    });

    // Find start position to mark the initial path
    for (let i = 0; i < path.length - 1; i++) {
        const [row, col] = path[i];
        const cellIndex = row * currentGrid[0].length + col;
        const cell = cells[cellIndex];

        if (cell.classList.contains('empty') || cell.classList.contains('key')) {
            cell.classList.add('path');
        }
    }

    // Animate agent moving along the path
    for (let i = 0; i < path.length; i++) {
        const [row, col] = path[i];
        const cellIndex = row * currentGrid[0].length + col;
        const cell = cells[cellIndex];

        // Remove agent from previous position
        const prevAgent = gridElement.querySelector('.cell.agent');
        if (prevAgent) {
            prevAgent.classList.remove('agent');
        }

        // Add agent to current position
        cell.classList.add('agent');

        // Wait before next move
        await sleep(500);
    }
}

// Utility: Sleep function for animation delay
function sleep(ms) {
    return new Promise(resolve => setTimeout(resolve, ms));
}

// Reset grid to default
function resetGrid() {
    if (isAnimating) return;
    loadGrid(defaultGrid);
}

// Generate random maze
function generateRandomMaze() {
    if (isAnimating) return;

    const size = 6;
    const grid = [];

    // Find positions for S, K, D, E
    const positions = {
        start: { row: 0, col: 0 },
        exit: { row: size - 1, col: size - 1 },
        key: null,
        door: null
    };

    // Create empty grid
    for (let i = 0; i < size; i++) {
        grid[i] = [];
        for (let j = 0; j < size; j++) {
            grid[i][j] = '.';
        }
    }

    // Place start
    grid[0][0] = 'S';

    // Place exit
    grid[size - 1][size - 1] = 'E';

    // Generate random walls (about 25% of cells)
    for (let i = 0; i < size; i++) {
        for (let j = 0; j < size; j++) {
            if ((i === 0 && j === 0) || (i === size - 1 && j === size - 1)) continue;
            if (Math.random() < 0.25) {
                grid[i][j] = '#';
            }
        }
    }

    // Find valid positions for key and door
    const emptyPositions = [];
    for (let i = 0; i < size; i++) {
        for (let j = 0; j < size; j++) {
            if (grid[i][j] === '.') {
                emptyPositions.push({ row: i, col: j });
            }
        }
    }

    // Shuffle and place key and door
    shuffleArray(emptyPositions);

    if (emptyPositions.length >= 2) {
        const keyPos = emptyPositions.pop();
        const doorPos = emptyPositions.pop();
        grid[keyPos.row][keyPos.col] = 'K';
        grid[doorPos.row][doorPos.col] = 'D';
    } else if (emptyPositions.length === 1) {
        // Only room for one of them
        const keyPos = emptyPositions.pop();
        grid[keyPos.row][keyPos.col] = 'K';
    }

    loadGrid(grid);
}

// Fisher-Yates shuffle
function shuffleArray(array) {
    for (let i = array.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [array[i], array[j]] = [array[j], array[i]];
    }
    return array;
}