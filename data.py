import json
import math
import networkx as nx


def load_network(path):
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    G = nx.DiGraph()

    nodes = data["nodes"]
    links = data["links"]

    for name, x, y in zip(nodes["name"], nodes["x"], nodes["y"]):
        G.add_node(name, x=x, y=y)

    for b, cap, spd in zip(
        links["between"],
        links["capacity"],
        links["speedmax"]
    ):
        u, v = b[0], b[1]
        x1, y1 = G.nodes[u]["x"], G.nodes[u]["y"]
        x2, y2 = G.nodes[v]["x"], G.nodes[v]["y"]

        length = math.hypot(x2 - x1, y2 - y1)
        t0 = length / spd

        for a, b in [(u, v), (v, u)]:
            G.add_edge(
                a, b,
                capacity=cap,
                length=length,
                t0=t0,
                flow=0.0,
                time=t0
            )

    return G


def load_demand(path):
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    return list(zip(data["from"], data["to"], data["amount"]))
