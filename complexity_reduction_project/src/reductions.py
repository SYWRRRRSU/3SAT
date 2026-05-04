import networkx as nx

from sat_parser import literal_to_display


def is_complement(lit1, lit2):
    return lit1 == f"-{lit2}" or lit2 == f"-{lit1}"


def build_reduction_graph(clauses):
    G = nx.Graph()
    labels = {}
    node_literals = {}
    clause_edges = []
    complement_edges = []

    for clause_index, clause in enumerate(clauses, start=1):
        clause_nodes = []

        for literal_index, literal in enumerate(clause, start=1):
            node_name = f"C{clause_index}_{literal_index}"
            clause_nodes.append(node_name)
            node_literals[node_name] = literal
            labels[node_name] = f"C{clause_index}:{literal_to_display(literal)}"
            G.add_node(
                node_name,
                literal=literal,
                clause_index=clause_index,
                literal_index=literal_index,
            )

        for i in range(3):
            for j in range(i + 1, 3):
                edge = (clause_nodes[i], clause_nodes[j])
                G.add_edge(*edge, edge_type="clause")
                clause_edges.append(edge)

    nodes = list(G.nodes)
    for i, node1 in enumerate(nodes):
        for node2 in nodes[i + 1 :]:
            if G.nodes[node1]["clause_index"] == G.nodes[node2]["clause_index"]:
                continue
            if is_complement(node_literals[node1], node_literals[node2]):
                edge = (node1, node2)
                G.add_edge(*edge, edge_type="complement")
                complement_edges.append(edge)

    return G, labels, clause_edges, complement_edges
