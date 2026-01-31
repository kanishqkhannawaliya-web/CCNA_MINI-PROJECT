# main.py
from topology import Topology
from subnet_calc import network_info, split_subnets
from prettytable import PrettyTable
import sys

def sample_topology():
    t = Topology()
    # add nodes
    for n in ["R1","R2","R3","SW1","H1","H2","H3"]:
        t.add_node(n)
    # add links with cost and latency (ms)
    t.add_link("R1","R2", cost=1, latency=5)
    t.add_link("R2","R3", cost=1, latency=8)
    t.add_link("R1","SW1", cost=5, latency=2)
    t.add_link("SW1","H1", cost=1, latency=1)
    t.add_link("SW1","H2", cost=1, latency=1)
    t.add_link("R3","H3", cost=2, latency=10)
    return t

def print_nodes_and_links(t):
    print("\nNodes:")
    print(t.nodes())
    print("\nLinks (u, v, attrs):")
    for u,v,attrs in t.links():
        print(u, v, attrs)

def run_cli():
    topo = sample_topology()
    print("=== CCNA Mini Project: Network Simulator ===")
    while True:
        print("\nMenu:")
        print("1. Show nodes & links")
        print("2. Shortest path (by cost)")
        print("3. Simulate ping (calculate latency along path)")
        print("4. Visualize topology (show graph)")
        print("5. Subnet helper - network info")
        print("6. Subnet helper - split subnets")
        print("7. Exit")
        choice = input("Choose option: ").strip()
        if choice == '1':
            print_nodes_and_links(topo)
        elif choice == '2':
            src = input("Source node: ").strip()
            dst = input("Dest node: ").strip()
            path, total = topo.shortest_path(src, dst)
            if path:
                print("Path:", " -> ".join(path))
                print("Total cost:", total)
            else:
                print("No path or invalid nodes.")
        elif choice == '3':
            src = input("Source node: ").strip()
            dst = input("Dest node: ").strip()
            path, _ = topo.shortest_path(src, dst)
            if not path:
                print("No path.")
            else:
                latency = topo.path_latency(path)
                print("Simulated ping: path = {} ; total latency = {} ms".format("->".join(path), latency))
        elif choice == '4':
            fname = input("Enter filename to save (or press Enter to display): ").strip()
            if fname == "":
                topo.visualize(show=True)
            else:
                topo.visualize(filename=fname, show=False)
                print("Saved image to", fname)
        elif choice == '5':
            net = input("Enter network (e.g., 192.168.1.0/24): ").strip()
            try:
                info = network_info(net)
                t = PrettyTable()
                for k,v in info.items():
                    t.add_row([k, str(v)])
                print(t)
            except Exception as e:
                print("Error:", e)
        elif choice == '6':
            net = input("Network (e.g., 192.168.0.0/24): ").strip()
            new_p = int(input("New prefix length (e.g., 26): ").strip())
            try:
                subs = split_subnets(net, new_p)
                print("Subnets:")
                for s in subs:
                    print(" ", s)
            except Exception as e:
                print("Error:", e)
        elif choice == '7':
            print("Exiting.")
            sys.exit(0)
        else:
            print("Invalid option")

if __name__ == "__main__":
    run_cli()