from dataclasses import dataclass, asdict
from typing import List, Dict, Any, Optional

@dataclass
class ExecutionState:
    step: int
    action: str
    array: Optional[List[int]] = None
    elements: Optional[List[int]] = None
    swapped_indices: Optional[List[int]] = None
    compared_indices: Optional[List[int]] = None
    sorted_indices: Optional[List[int]] = None
    message: str = ""
    graph_nodes: Optional[List[Dict]] = None
    graph_edges: Optional[List[Dict]] = None
    visited_nodes: Optional[List[str]] = None
    current_node: Optional[str] = None
    path: Optional[List[str]] = None
    distances: Optional[Dict[str, float]] = None

    def to_dict(self):
        return {k: v for k, v in asdict(self).items() if v is not None}

