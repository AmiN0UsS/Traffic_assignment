import networkx as nx
from network import update_travel_times


def all_or_nothing(G, demands):
    # 清空流量
    for u, v in G.edges():
        G[u][v]["flow"] = 0.0

    update_travel_times(G)

    for o, d, q in demands:
        path = nx.shortest_path(G, o, d, weight="time")
        for i in range(len(path) - 1):
            G[path[i]][path[i + 1]]["flow"] += q

    update_travel_times(G)
    return G


def incremental_assignment(G, demands, steps=(0.25, 0.25, 0.25, 0.25)):
    for u, v in G.edges():
        G[u][v]["flow"] = 0.0

    for frac in steps:
        update_travel_times(G)

        for o, d, q in demands:
            dq = q * frac
            path = nx.shortest_path(G, o, d, weight="time")
            for i in range(len(path) - 1):
                G[path[i]][path[i + 1]]["flow"] += dq

    update_travel_times(G)
    return G
