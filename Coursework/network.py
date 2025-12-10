def file_to_edge_list(file_name):
    """
    Returns a collection of edges of integer pairs as an edge list structure.
    
    Args:
        file_name: path to the file containing edge data
        
    Returns:
        list of tuples representing edges
    """
    edges = []
    with open(file_name, 'r') as f:
        for line in f:
            line = line.strip()
            if line:
                node1, node2 = map(int, line.split())
                edges.append((node1, node2))
    return edges

file_name = 
print(file_to_edge_list('dolphins.csv'))

def edge_to_neighbour_list_1(edges):
    """
    Returns a neighbour list dictionary representation from an edge list.
    
    Args:
        edges: list of tuples representing edges
        
    Returns:
        dict mapping each node to a list of its neighbours
    """
    neighbour_list = {}
    
    for node1, node2 in edges:
        if node1 not in neighbour_list:
            neighbour_list[node1] = []
        if node2 not in neighbour_list:
            neighbour_list[node2] = []
        
        neighbour_list[node1].append(node2)
        neighbour_list[node2].append(node1)
    
    return neighbour_list


def edge_to_neighbour_list_2(edges):
    """
    Returns a neighbour list dictionary (more efficient implementation using sets).
    
    Args:
        edges: list of tuples representing edges
        
    Returns:
        dict mapping each node to a list of its neighbours
    """
    neighbour_list = {}
    
    for node1, node2 in edges:
        if node1 not in neighbour_list:
            neighbour_list[node1] = set()
        if node2 not in neighbour_list:
            neighbour_list[node2] = set()
        
        neighbour_list[node1].add(node2)
        neighbour_list[node2].add(node1)
    
    # Convert sets to lists
    for node in neighbour_list:
        neighbour_list[node] = list(neighbour_list[node])
    
    return neighbour_list


def inspect_node(network=None, node=None):
    """
    Returns a list of edges associated with the specified node.
    
    Args:
        network: edge list (if provided) or None
        node: single node (if provided) or neighbour list (if network is None)
        
    Returns:
        list of edges associated with the node
    """
    edges = []
    
    if network is not None and node is not None:
        # Given edge list and node
        for edge in network:
            if edge[0] == node or edge[1] == node:
                edges.append(edge)
    elif node is None:
        # Given neighbour list as first argument
        neighbour_list = network
        if isinstance(neighbour_list, dict):
            # If a single node's neighbour list is passed
            if all(isinstance(v, list) for v in neighbour_list.values()):
                # Full neighbour list dict
                for n, neighbours in neighbour_list.items():
                    for neighbour in neighbours:
                        edge = tuple(sorted([n, neighbour]))
                        if edge not in edges:
                            edges.append(edge)
    else:
        # Given neighbour list representation (node is actually the full dict)
        neighbour_list = network
        if isinstance(neighbour_list, dict):
            for n, neighbours in neighbour_list.items():
                for neighbour in neighbours:
                    edge = tuple(sorted([n, neighbour]))
                    if edge not in edges:
                        edges.append(edge)
    
    return edges


def get_degree_statistics(neighbour_list):
    """
    Returns degree statistics: maximum, minimum, average, and most common degree.
    
    Args:
        neighbour_list: dict mapping nodes to their neighbours
        
    Returns:
        tuple of (max_degree, min_degree, avg_degree, most_common_degree)
    """
    if not neighbour_list:
        return (0, 0, 0.0, 0)
    
    degrees = [len(neighbours) for neighbours in neighbour_list.values()]
    
    max_degree = max(degrees)
    min_degree = min(degrees)
    avg_degree = sum(degrees) / len(degrees)
    
    # Calculate most common degree using lambda
    degree_counts = {}
    for degree in degrees:
        degree_counts[degree] = degree_counts.get(degree, 0) + 1
    
    most_common_degree = max(degree_counts.keys(), key=lambda d: degree_counts[d])
    
    return (max_degree, min_degree, avg_degree, most_common_degree)


def get_clustering_coefficient(network, node):
    """
    Returns the clustering coefficient for a specified node.
    
    Args:
        network: neighbour list representation
        node: the node to calculate clustering coefficient for
        
    Returns:
        float representing the clustering coefficient
    """
    if node not in network:
        return 0.0
    
    neighbours = network[node]
    k = len(neighbours)
    
    if k < 2:
        return 0.0
    
    # Count edges between neighbours
    edges_between_neighbours = 0
    for i in range(len(neighbours)):
        for j in range(i + 1, len(neighbours)):
            if neighbours[j] in network[neighbours[i]]:
                edges_between_neighbours += 1
    
    # Clustering coefficient formula
    max_possible_edges = k * (k - 1) / 2
    clustering_coefficient = edges_between_neighbours / max_possible_edges
    
    return clustering_coefficient
