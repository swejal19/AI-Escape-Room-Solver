"""
Flask Backend for AI Escape Room Solver
Provides REST API endpoint for A* search algorithm
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from solver import solve_escape_room

app = Flask(__name__)
CORS(app)


@app.route('/solve', methods=['POST'])
def solve():
    """
    Solve the escape room puzzle using A* search algorithm

    Expected JSON input:
    {
        "grid": [
            ["S", ".", "K", "."],
            ["#", "#", ".", "D"],
            [".", ".", ".", "#"],
            [".", "#", ".", "E"]
        ]
    }

    Returns:
    {
        "path": [[x, y], ...],
        "nodes_explored": int,
        "success": bool,
        "message": str
    }
    """
    try:
        data = request.get_json()

        if not data or 'grid' not in data:
            return jsonify({
                "success": False,
                "message": "Missing 'grid' in request body",
                "path": [],
                "nodes_explored": 0
            }), 400

        grid = data['grid']

        # Validate grid
        if not isinstance(grid, list) or len(grid) == 0:
            return jsonify({
                "success": False,
                "message": "Grid must be a non-empty 2D array",
                "path": [],
                "nodes_explored": 0
            }), 400

        # Validate each row
        for row in grid:
            if not isinstance(row, list):
                return jsonify({
                    "success": False,
                    "message": "Grid must be a 2D array",
                    "path": [],
                    "nodes_explored": 0
                }), 400

        # Solve the escape room
        result = solve_escape_room(grid)

        return jsonify(result), 200 if result['success'] else 404

    except Exception as e:
        return jsonify({
            "success": False,
            "message": f"Error: {str(e)}",
            "path": [],
            "nodes_explored": 0
        }), 500


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "service": "AI Escape Room Solver"
    }), 200


if __name__ == '__main__':
    app.run(debug=True, port=5000)