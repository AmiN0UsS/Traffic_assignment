import matplotlib.pyplot as plt
import networkx as nx


def plot_network(G, title="Traffic Assignment"):
    pos = {n: (G.nodes[n]["x"], G.nodes[n]["y"]) for n in G.nodes}

    flows = [G[u][v]["flow"] for u, v in G.edges()]
    max_flow = max(flows) if flows else 1.0
    widths = [3 * f / max_flow for f in flows]

    plt.figure(figsize=(8, 6))
    nx.draw(
        G, pos,
        with_labels=True,
        node_size=800,
        width=widths,
        arrows=False
    )

    edge_labels = {
        (u, v): f"{G[u][v]['flow']:.0f}"
        for u, v in G.edges()
    }
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)

    plt.title(title)
    plt.axis("equal")
    plt.show()
