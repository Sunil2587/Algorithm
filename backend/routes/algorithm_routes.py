from flask import Blueprint, request, jsonify
from algorithms.sorting import SortingAlgorithms
from algorithms.searching import SearchingAlgorithms
from algorithms.graph import GraphAlgorithms

algorithm_bp = Blueprint('algorithms', __name__, url_prefix='/api')

ALGORITHMS_INFO = {
    'bubble_sort': {
        'name': 'Bubble Sort',
        'category': 'sorting',
        'time_complexity': 'O(n²)',
        'space_complexity': 'O(1)',
        'description': 'Repeatedly steps through the array, compares adjacent elements and swaps them if needed.'
    },
    'merge_sort': {
        'name': 'Merge Sort',
        'category': 'sorting',
        'time_complexity': 'O(n log n)',
        'space_complexity': 'O(n)',
        'description': 'Divide-and-conquer algorithm that divides array in half, sorts, and merges.'
    },
    'quick_sort': {
        'name': 'Quick Sort',
        'category': 'sorting',
        'time_complexity': 'O(n log n) avg, O(n²) worst',
        'space_complexity': 'O(log n)',
        'description': 'Picks a pivot element and partitions array around it.'
    },
    'linear_search': {
        'name': 'Linear Search',
        'category': 'searching',
        'time_complexity': 'O(n)',
        'space_complexity': 'O(1)',
        'description': 'Searches array by checking each element sequentially.'
    },
    'binary_search': {
        'name': 'Binary Search',
        'category': 'searching',
        'time_complexity': 'O(log n)',
        'space_complexity': 'O(1)',
        'description': 'Efficient search on sorted array by eliminating half of remaining elements.'
    },
    'bfs': {
        'name': 'Breadth-First Search',
        'category': 'graph',
        'time_complexity': 'O(V + E)',
        'space_complexity': 'O(V)',
        'description': 'Explores graph level by level, visiting all neighbors before deeper nodes.'
    },
    'dfs': {
        'name': 'Depth-First Search',
        'category': 'graph',
        'time_complexity': 'O(V + E)',
        'space_complexity': 'O(V)',
        'description': 'Explores graph by going deep first, backtracking when no unvisited neighbors.'
    },
    'dijkstra': {
        'name': 'Dijkstra Shortest Path',
        'category': 'graph',
        'time_complexity': 'O((V + E) log V)',
        'space_complexity': 'O(V)',
        'description': 'Finds shortest path between nodes using greedy approach with priority queue.'
    }
}

@algorithm_bp.route('/algorithms', methods=['GET'])
def get_algorithms():
    """Get list of all algorithms with metadata"""
    return jsonify({
        'algorithms': ALGORITHMS_INFO
    })

@algorithm_bp.route('/algorithm-details/<algorithm_id>', methods=['GET'])
def get_algorithm_details(algorithm_id):
    """Get detailed information about specific algorithm"""
    if algorithm_id not in ALGORITHMS_INFO:
        return jsonify({'error': 'Algorithm not found'}), 404

    return jsonify(ALGORITHMS_INFO[algorithm_id])

@algorithm_bp.route('/run-algorithm', methods=['POST'])
def run_algorithm():
    """Execute algorithm and return step-by-step states"""
    try:
        data = request.json
        algorithm = data.get('algorithm')
        input_data = data.get('input_data')
        target = data.get('target')

        if not algorithm:
            return jsonify({'error': 'Algorithm not specified'}), 400

        if not input_data:
            return jsonify({'error': 'Input data not provided'}), 400

        states = []

        # Sorting algorithms
        if algorithm == 'bubble_sort':
            states = SortingAlgorithms.bubble_sort(input_data)
        elif algorithm == 'merge_sort':
            states = SortingAlgorithms.merge_sort(input_data)
        elif algorithm == 'quick_sort':
            states = SortingAlgorithms.quick_sort(input_data)

        # Searching algorithms
        elif algorithm == 'linear_search':
            if target is None:
                return jsonify({'error': 'Target value required for linear search'}), 400
            states = SearchingAlgorithms.linear_search(input_data, target)
        elif algorithm == 'binary_search':
            if target is None:
                return jsonify({'error': 'Target value required for binary search'}), 400
            states = SearchingAlgorithms.binary_search(input_data, target)

        # Graph algorithms
        elif algorithm == 'bfs':
            nodes = data.get('nodes')
            edges = data.get('edges')
            start = data.get('start')
            if not nodes or not edges or not start:
                return jsonify({'error': 'Nodes, edges, and start node required'}), 400
            states = GraphAlgorithms.bfs(nodes, edges, start)
        elif algorithm == 'dfs':
            nodes = data.get('nodes')
            edges = data.get('edges')
            start = data.get('start')
            if not nodes or not edges or not start:
                return jsonify({'error': 'Nodes, edges, and start node required'}), 400
            states = GraphAlgorithms.dfs(nodes, edges, start)
        elif algorithm == 'dijkstra':
            nodes = data.get('nodes')
            edges = data.get('edges')
            start = data.get('start')
            if not nodes or not edges or not start:
                return jsonify({'error': 'Nodes, edges, and start node required'}), 400
            states = GraphAlgorithms.dijkstra(nodes, edges, start)

        else:
            return jsonify({'error': 'Unknown algorithm'}), 400

        return jsonify({
            'algorithm': algorithm,
            'total_steps': len(states),
            'states': [state.to_dict() for state in states]
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500

