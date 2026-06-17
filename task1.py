import networkx as nx


def build_graph():
    graph = nx.DiGraph()

    # Источник
    graph.add_edge("Source", "Термінал 1", capacity=60)
    graph.add_edge("Source", "Термінал 2", capacity=55)

    edges = [
        ("Термінал 1", "Склад 1", 25),
        ("Термінал 1", "Склад 2", 20),
        ("Термінал 1", "Склад 3", 15),

        ("Термінал 2", "Склад 3", 15),
        ("Термінал 2", "Склад 4", 30),
        ("Термінал 2", "Склад 2", 10),

        ("Склад 1", "Магазин 1", 15),
        ("Склад 1", "Магазин 2", 10),
        ("Склад 1", "Магазин 3", 20),

        ("Склад 2", "Магазин 4", 15),
        ("Склад 2", "Магазин 5", 10),
        ("Склад 2", "Магазин 6", 25),

        ("Склад 3", "Магазин 7", 20),
        ("Склад 3", "Магазин 8", 15),
        ("Склад 3", "Магазин 9", 10),

        ("Склад 4", "Магазин 10", 20),
        ("Склад 4", "Магазин 11", 10),
        ("Склад 4", "Магазин 12", 15),
        ("Склад 4", "Магазин 13", 5),
        ("Склад 4", "Магазин 14", 10),
    ]

    for u, v, capacity in edges:
        graph.add_edge(u, v, capacity=capacity)

    # Сток
    for i in range(1, 15):
        graph.add_edge(f"Магазин {i}", "Sink", capacity=999)

    return graph


def print_flows(flow_dict):
    print("\n" + "=" * 70)
    print("ПОТОКИ ВІД ТЕРМІНАЛІВ ДО СКЛАДІВ")
    print("=" * 70)

    terminals = ["Термінал 1", "Термінал 2"]

    for terminal in terminals:
        for warehouse, flow in flow_dict[terminal].items():
            if flow > 0:
                print(f"{terminal:<15} -> {warehouse:<10} : {flow}")

    print("\n" + "=" * 70)
    print("ПОТОКИ ВІД СКЛАДІВ ДО МАГАЗИНІВ")
    print("=" * 70)

    warehouses = [
        "Склад 1",
        "Склад 2",
        "Склад 3",
        "Склад 4"
    ]

    for warehouse in warehouses:
        for destination, flow in flow_dict[warehouse].items():

            if destination.startswith("Магазин") and flow > 0:
                print(
                    f"{warehouse:<10} -> "
                    f"{destination:<12} : "
                    f"{flow}"
                )


def print_statistics(flow_dict):
    print("\n" + "=" * 70)
    print("СТАТИСТИКА")
    print("=" * 70)

    terminals = ["Термінал 1", "Термінал 2"]

    print("\nЗавантаження терміналів:")

    for terminal in terminals:
        total = sum(flow_dict[terminal].values())
        print(f"{terminal}: {total}")

    warehouses = [
        "Склад 1",
        "Склад 2",
        "Склад 3",
        "Склад 4"
    ]

    print("\nЗавантаження складів:")

    for warehouse in warehouses:
        total = 0

        for store, flow in flow_dict[warehouse].items():
            if store.startswith("Магазин"):
                total += flow

        print(f"{warehouse}: {total}")


def main():
    graph = build_graph()

    max_flow, flow_dict = nx.maximum_flow(
        graph,
        "Source",
        "Sink",
        flow_func=nx.algorithms.flow.edmonds_karp
    )

    print("=" * 70)
    print(f"МАКСИМАЛЬНИЙ ПОТІК: {max_flow}")
    print("=" * 70)

    print_flows(flow_dict)
    print_statistics(flow_dict)


if __name__ == "__main__":
    main()