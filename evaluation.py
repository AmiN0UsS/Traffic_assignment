def total_travel_time(G):
    """
    路网总出行时间
    """
    total = 0.0
    for u, v, data in G.edges(data=True):
        total += data["flow"] * data["time"]
    return total
