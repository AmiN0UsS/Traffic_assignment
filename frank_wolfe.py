import networkx as nx
from network import update_travel_times


def beckmann_objective(G):
    """Beckmann 目标函数"""
    obj = 0.0
    for u, v, data in G.edges(data=True):
        q = data["flow"]
        t0 = data["t0"]
        cap = data["capacity"]
        obj += t0 * (q + q**3 / (3 * cap**2))
    return obj


def all_or_nothing_aux(G, demands):
    """辅助 AON：返回新流量字典，不直接改 G"""
    aux_flow = {(u, v): 0.0 for u, v in G.edges()}

    for o, d, q in demands:
        path = nx.shortest_path(G, o, d, weight="time")
        for i in range(len(path) - 1):
            aux_flow[(path[i], path[i + 1])] += q

    return aux_flow


def line_search(G, aux_flow):
    """
    对 α ∈ [0,1] 做简单离散搜索
    （作业级别完全够用）
    """
    best_alpha = 0.0
    best_obj = float("inf")

    original_flow = {(u, v): G[u][v]["flow"] for u, v in G.edges()}

    for alpha in [i / 20 for i in range(21)]:  # 0,0.05,...,1
        for u, v in G.edges():
            G[u][v]["flow"] = (
                original_flow[(u, v)]
                + alpha * (aux_flow[(u, v)] - original_flow[(u, v)])
            )

        obj = beckmann_objective(G)
        if obj < best_obj:
            best_obj = obj
            best_alpha = alpha

    # 恢复
    for u, v in G.edges():
        G[u][v]["flow"] = original_flow[(u, v)]

    return best_alpha


def frank_wolfe(G, demands, max_iter=20, tol=1e-3):
    # 初始化：全有全无
    for u, v in G.edges():
        G[u][v]["flow"] = 0.0

    update_travel_times(G)
    aux_flow = all_or_nothing_aux(G, demands)
    for u, v in G.edges():
        G[u][v]["flow"] = aux_flow[(u, v)]

    prev_obj = beckmann_objective(G)

    for it in range(max_iter):
        update_travel_times(G)

        aux_flow = all_or_nothing_aux(G, demands)
        alpha = line_search(G, aux_flow)

        for u, v in G.edges():
            G[u][v]["flow"] += alpha * (
                aux_flow[(u, v)] - G[u][v]["flow"]
            )

        obj = beckmann_objective(G)

        print(
            f"FW Iter {it+1:02d} | alpha={alpha:.2f} | obj={obj:.2f}"
        )

        if abs(prev_obj - obj) / prev_obj < tol:
            break
        prev_obj = obj

    update_travel_times(G)
    return G
