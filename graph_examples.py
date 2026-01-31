from topology import Topology

# 🌟 Example 1: Star Topology
t = Topology()
t.add_node("SW1")
for i in range(1, 6):
    t.add_node(f"H{i}")
    t.add_link("SW1", f"H{i}", latency=1, cost=1)

# Visualize the graph
t.visualize()
