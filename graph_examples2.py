from topology import Topology

t = Topology()
# Core routers
t.add_node("CORE1")
t.add_node("CORE2")

# Distribution switches
for d in ["DIST1", "DIST2", "DIST3"]:
    t.add_node(d)
    t.add_link("CORE1", d, cost=2)
    t.add_link("CORE2", d, cost=2)

# Access hosts
for h in ["H1","H2","H3","H4","H5","H6"]:
    t.add_node(h)
for i, h in enumerate(["H1","H2","H3","H4","H5","H6"]):
    t.add_link(["DIST1","DIST2","DIST3"][i//2], h, cost=1)

t.visualize()