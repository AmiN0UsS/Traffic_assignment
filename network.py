def travel_time(edge):
    """
    t(q) = t0 * (1 + (q / cap)^2)
    """
    q = edge["flow"]
    cap = edge["capacity"]
    t0 = edge["t0"]
    return t0 * (1 + (q / cap) ** 2)


def update_travel_times(G):
    for u, v, data in G.edges(data=True):
        data["time"] = travel_time(data)
