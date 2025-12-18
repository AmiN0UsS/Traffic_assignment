from data import load_network, load_demand
from assignment import all_or_nothing, incremental_assignment
from frank_wolfe import frank_wolfe
from evaluation import total_travel_time
from visualize import plot_network


def run_case(network_file, demand_file, title):
    print(f"\n===== {title} =====")

    # AON
    G = load_network(network_file)
    demands = load_demand(demand_file)
    G1 = all_or_nothing(G, demands)
    print("AON 总出行时间:", total_travel_time(G1))
    plot_network(G1, f"{title} - AON")

    # IA
    G = load_network(network_file)
    G2 = incremental_assignment(G, demands)
    print("IA 总出行时间:", total_travel_time(G2))
    plot_network(G2, f"{title} - IA")

    # FW
    G = load_network(network_file)
    G3 = frank_wolfe(G, demands)
    print("FW 总出行时间:", total_travel_time(G3))
    plot_network(G3, f"{title} - FW")



if __name__ == "__main__":
    run_case(
        "network_base.json",
        "demand_base.json",
        "原始需求场景"
    )

    run_case(
        "network_base.json",
        "demand_high.json",
        "高负荷需求场景"
    )
