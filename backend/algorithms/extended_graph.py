"""
Extended Graph Algorithms Module
Includes: BFS, DFS, Dijkstra, Kruskal, Prim's MST
"""

from models.execution_state import ExecutionState
from collections import deque, defaultdict
from typing import List, Dict, Tuple
import heapq

class ExtendedGraphAlgorithms:

    @staticmethod
    def bfs(nodes: List[str], edges: List[Tuple[str, str]], start: str):
        """Breadth-First Search - Explores level by level"""
        try:
            states = []
            step = 0
            graph = defaultdict(list)

            for src, dst in edges:
                graph[src].append(dst)
                graph[dst].append(src)

            visited = set()
            queue = deque([start])
            visited.add(start)
            traversal_order = []

            step += 1
            states.append(ExecutionState(
                step=step,
                action="start",
                visited_nodes=list(visited),
                current_node=start,
                message=f"Starting BFS from node {start}"
            ))

            while queue:
                node = queue.popleft()
                traversal_order.append(node)

                step += 1
                states.append(ExecutionState(
                    step=step,
                    action="dequeue",
                    visited_nodes=list(visited),
                    current_node=node,
                    message=f"Dequeued node {node}"
                ))

                for neighbor in graph[node]:
                    step += 1
                    states.append(ExecutionState(
                        step=step,
                        action="explore",
                        visited_nodes=list(visited),
                        current_node=node,
                        next_node=neighbor,
                        message=f"Exploring edge {node}→{neighbor}"
                    ))

                    if neighbor not in visited:
                        visited.add(neighbor)
                        queue.append(neighbor)
                        step += 1
                        states.append(ExecutionState(
                            step=step,
                            action="visit",
                            visited_nodes=list(visited),
                            current_node=neighbor,
                            message=f"Visited node {neighbor}, added to queue"
                        ))
                    else:
                        step += 1
                        states.append(ExecutionState(
                            step=step,
                            action="skip",
                            visited_nodes=list(visited),
                            message=f"Node {neighbor} already visited, skipping"
                        ))

            step += 1
            states.append(ExecutionState(
                step=step,
                action="complete",
                visited_nodes=list(visited),
                message=f"✓ BFS complete! Traversal order: {' → '.join(traversal_order)}"
            ))

            return states
        except Exception as e:
            return [ExecutionState(step=0, action='error', message=f'BFS error: {e}')]

    @staticmethod
    def dfs(nodes: List[str], edges: List[Tuple[str, str]], start: str):
        """Depth-First Search - Explores deeply before backtracking"""
        try:
            states = []
            step = 0
            graph = defaultdict(list)

            for src, dst in edges:
                graph[src].append(dst)
                graph[dst].append(src)

            visited = set()
            traversal_order = []

            step += 1
            states.append(ExecutionState(
                step=step,
                action="start",
                visited_nodes=list(visited),
                current_node=start,
                message=f"Starting DFS from node {start}"
            ))

            def dfs_helper(node):
                nonlocal step
                visited.add(node)
                traversal_order.append(node)

                step += 1
                states.append(ExecutionState(
                    step=step,
                    action="visit",
                    visited_nodes=list(visited),
                    current_node=node,
                    message=f"Visited node {node} (depth first)"
                ))

                for neighbor in graph[node]:
                    step += 1
                    states.append(ExecutionState(
                        step=step,
                        action="explore",
                        visited_nodes=list(visited),
                        current_node=node,
                        next_node=neighbor,
                        message=f"Exploring edge {node}→{neighbor}"
                    ))

                    if neighbor not in visited:
                        step += 1
                        states.append(ExecutionState(
                            step=step,
                            action="recurse",
                            visited_nodes=list(visited),
                            message=f"Recursively visiting {neighbor}"
                        ))
                        dfs_helper(neighbor)
                    else:
                        step += 1
                        states.append(ExecutionState(
                            step=step,
                            action="skip",
                            visited_nodes=list(visited),
                            message=f"Node {neighbor} already visited"
                        ))

            dfs_helper(start)

            step += 1
            states.append(ExecutionState(
                step=step,
                action="complete",
                visited_nodes=list(visited),
                message=f"✓ DFS complete! Traversal order: {' → '.join(traversal_order)}"
            ))

            return states
        except Exception as e:
            return [ExecutionState(step=0, action='error', message=f'DFS error: {e}')]

    @staticmethod
    def dijkstra(nodes: List[str], edges: List[Tuple[str, str, int]], start: str):
        """Dijkstra's Shortest Path - Finds shortest path from start to all nodes"""
        try:
            states = []
            step = 0
            graph = defaultdict(list)

            for src, dst, weight in edges:
                graph[src].append((dst, weight))
                graph[dst].append((src, weight))

            distances = {node: float('inf') for node in nodes}
            distances[start] = 0
            visited = set()
            previous = {node: None for node in nodes}
            pq = [(0, start)]

            step += 1
            states.append(ExecutionState(
                step=step,
                action="initialize",
                distances=distances.copy(),
                message=f"Starting Dijkstra from {start}"
            ))

            while pq:
                current_dist, current_node = heapq.heappop(pq)

                if current_node in visited:
                    continue

                visited.add(current_node)
                step += 1
                states.append(ExecutionState(
                    step=step,
                    action="visit",
                    visited_nodes=list(visited),
                    current_node=current_node,
                    distances=distances.copy(),
                    message=f"Visiting node {current_node} with distance {current_dist}"
                ))

                for neighbor, weight in graph[current_node]:
                    step += 1
                    states.append(ExecutionState(
                        step=step,
                        action="check_edge",
                        visited_nodes=list(visited),
                        current_node=current_node,
                        next_node=neighbor,
                        message=f"Checking edge {current_node}→{neighbor} (weight: {weight})"
                    ))

                    distance = current_dist + weight

                    if distance < distances[neighbor]:
                        distances[neighbor] = distance
                        previous[neighbor] = current_node
                        heapq.heappush(pq, (distance, neighbor))

                        step += 1
                        states.append(ExecutionState(
                            step=step,
                            action="update_distance",
                            distances=distances.copy(),
                            message=f"Updated distance to {neighbor}: {distance}"
                        ))
                    else:
                        step += 1
                        states.append(ExecutionState(
                            step=step,
                            action="skip",
                            visited_nodes=list(visited),
                            message=f"Distance to {neighbor} already optimal"
                        ))

            step += 1
            distance_str = ", ".join([f"{node}:{distances[node]}" for node in nodes])
            states.append(ExecutionState(
                step=step,
                action="complete",
                distances=distances.copy(),
                message=f"✓ Dijkstra complete! Distances from {start}: {distance_str}"
            ))

            return states
        except Exception as e:
            return [ExecutionState(step=0, action='error', message=f'Dijkstra error: {e}')]

    @staticmethod
    def dfs_cycle_detection(nodes: List[str], edges: List[Tuple[str, str]]):
        """DFS for Cycle Detection - Detects if graph has cycles"""
        try:
            states = []
            step = 0
            graph = defaultdict(list)

            for src, dst in edges:
                graph[src].append(dst)

            visited = set()
            rec_stack = set()
            has_cycle = False
            cycle_nodes = []

            step += 1
            states.append(ExecutionState(
                step=step,
                action="start",
                visited_nodes=[],
                message="Starting cycle detection using DFS"
            ))

            def has_cycle_helper(node, path):
                nonlocal step, has_cycle, cycle_nodes

                visited.add(node)
                rec_stack.add(node)
                path.append(node)

                step += 1
                states.append(ExecutionState(
                    step=step,
                    action="visit",
                    visited_nodes=list(visited),
                    current_node=node,
                    message=f"Visiting node {node}"
                ))

                for neighbor in graph[node]:
                    if neighbor not in visited:
                        step += 1
                        states.append(ExecutionState(
                            step=step,
                            action="explore",
                            visited_nodes=list(visited),
                            current_node=node,
                            next_node=neighbor,
                            message=f"Exploring unvisited neighbor {neighbor}"
                        ))

                        if has_cycle_helper(neighbor, path.copy()):
                            return True

                    elif neighbor in rec_stack:
                        has_cycle = True
                        cycle_nodes = path + [neighbor]

                        step += 1
                        states.append(ExecutionState(
                            step=step,
                            action="cycle_found",
                            visited_nodes=list(visited),
                            message=f"✓ CYCLE DETECTED! Path: {' → '.join(cycle_nodes)}"
                        ))
                        return True

                rec_stack.remove(node)
                return False

            for node in nodes:
                if node not in visited:
                    has_cycle_helper(node, [])

            message = f"✓ Cycle Detection complete! Has cycle: {has_cycle}"
            if cycle_nodes:
                message += f" Cycle: {' → '.join(cycle_nodes)}"

            step += 1
            states.append(ExecutionState(
                step=step,
                action="complete",
                visited_nodes=list(visited),
                message=message
            ))

            return states
        except Exception as e:
            return [ExecutionState(step=0, action='error', message=f'Cycle Detection error: {e}')]

    @staticmethod
    def kruskal(nodes: List[str], edges: List[Tuple[str, str, int]]):
        """Kruskal's Minimum Spanning Tree - Greedy algorithm using Union-Find"""
        try:
            states = []
            step = 0
            # Sort edges by weight
            sorted_edges = sorted(edges, key=lambda x: x[2])
            mst = []
            parent = {node: node for node in nodes}
            rank = {node: 0 for node in nodes}

            def find(node):
                if parent[node] != node:
                    parent[node] = find(parent[node])
                return parent[node]

            def union(node1, node2):
                root1 = find(node1)
                root2 = find(node2)
                if root1 != root2:
                    if rank[root1] > rank[root2]:
                        parent[root2] = root1
                    elif rank[root1] < rank[root2]:
                        parent[root1] = root2
                    else:
                        parent[root2] = root1
                        rank[root1] += 1
                    return True
                return False

            step += 1
            states.append(ExecutionState(
                step=step,
                action="initialize",
                message=f"Starting Kruskal's MST with {len(nodes)} nodes and {len(edges)} edges"
            ))

            for src, dst, weight in sorted_edges:
                step += 1
                states.append(ExecutionState(
                    step=step,
                    action="consider_edge",
                    current_node=src,
                    next_node=dst,
                    message=f"Considering edge {src}→{dst} (weight: {weight})"
                ))

                if union(src, dst):
                    mst.append((src, dst, weight))
                    step += 1
                    states.append(ExecutionState(
                        step=step,
                        action="add_edge",
                        current_node=src,
                        next_node=dst,
                        message=f"✓ Added edge {src}→{dst} to MST"
                    ))
                else:
                    step += 1
                    states.append(ExecutionState(
                        step=step,
                        action="skip_edge",
                        current_node=src,
                        next_node=dst,
                        message=f"✗ Skipped edge {src}→{dst} (would create cycle)"
                    ))

            total_weight = sum(w for _, _, w in mst)
            step += 1
            states.append(ExecutionState(
                step=step,
                action="complete",
                message=f"✓ Kruskal's MST complete! Total weight: {total_weight}, Edges: {len(mst)}"
            ))

            return states
        except Exception as e:
            return [ExecutionState(step=0, action='error', message=f'Kruskal error: {e}')]

    @staticmethod
    def prim(nodes: List[str], edges: List[Tuple[str, str, int]], start: str):
        """Prim's Minimum Spanning Tree - Starts from vertex and grows the tree"""
        try:
            states = []
            step = 0
            graph = defaultdict(list)
            for src, dst, weight in edges:
                graph[src].append((dst, weight))
                graph[dst].append((src, weight))

            mst = []
            visited = set([start])
            edges_pq = [(weight, start, neighbor) for neighbor, weight in graph[start]]
            heapq.heapify(edges_pq)

            step += 1
            states.append(ExecutionState(
                step=step,
                action="initialize",
                visited_nodes=list(visited),
                current_node=start,
                message=f"Starting Prim's MST from {start}"
            ))

            while edges_pq:
                weight, src, dst = heapq.heappop(edges_pq)

                if dst in visited:
                    step += 1
                    states.append(ExecutionState(
                        step=step,
                        action="skip_edge",
                        visited_nodes=list(visited),
                        current_node=src,
                        next_node=dst,
                        message=f"Skipped edge {src}→{dst} (already visited)"
                    ))
                    continue

                visited.add(dst)
                mst.append((src, dst, weight))

                step += 1
                states.append(ExecutionState(
                    step=step,
                    action="add_edge",
                    visited_nodes=list(visited),
                    current_node=dst,
                    message=f"✓ Added edge {src}→{dst} (weight: {weight}) to MST"
                ))

                for neighbor, w in graph[dst]:
                    if neighbor not in visited:
                        heapq.heappush(edges_pq, (w, dst, neighbor))

            total_weight = sum(w for _, _, w in mst)
            step += 1
            states.append(ExecutionState(
                step=step,
                action="complete",
                visited_nodes=list(visited),
                message=f"✓ Prim's MST complete! Total weight: {total_weight}, Edges: {len(mst)}"
            ))

            return states
        except Exception as e:
            return [ExecutionState(step=0, action='error', message=f'Prim error: {e}')]

