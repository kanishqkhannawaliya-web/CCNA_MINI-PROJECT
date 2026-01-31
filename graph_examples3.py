from topology import Topology
import itertools

t = Topology()
routers = ["R1","R2","R3","R4"]
for r in routers:
    t.add_node(r)
for a,b in itertools.combinations(routers, 2):
    t.add_link(a, b, latency=2, cost=1)
t.visualize()
