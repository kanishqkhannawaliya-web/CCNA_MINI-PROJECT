# topology.py
import networkx as nx

class Topology:
    def __init__(self):
        self.g = nx.Graph()

    def add_node(self, name):
        self.g.add_node(name)

    def add_link(self, a, b, bandwidth=100, latency=1.0, cost=1):
        """
        Add undirected link between a and b.
        Attributes: bandwidth (Mbps), latency (ms), cost (routing metric)
        """
        self.g.add_edge(a, b, bandwidth=bandwidth, latency=latency, cost=cost)

    def nodes(self):
        return list(self.g.nodes)

    def links(self):
        return [(u, v, dict(self.g[u][v])) for u, v in self.g.edges]

    def shortest_path(self, src, dst, weight='cost'):
        """
        Returns list of nodes along the shortest path according to 'weight' attribute.
        Default weight = 'cost' (like routing metric)
        """
        try:
            path = nx.shortest_path(self.g, source=src, target=dst, weight=weight)
            total = nx.shortest_path_length(self.g, source=src, target=dst, weight=weight)
            return path, total
        except (nx.NetworkXNoPath, nx.NodeNotFound):
            return None, None

    def path_latency(self, path):
        """
        Sum of 'latency' attributes across edges in the path
        """
        if not path or len(path) < 2:
            return 0
        lat = 0.0
        for i in range(len(path)-1):
            a, b = path[i], path[i+1]
            lat += float(self.g[a][b].get('latency', 1.0))
        return lat

    def visualize(self, filename=None, show=True):
        import matplotlib.pyplot as plt
        pos = nx.spring_layout(self.g, seed=42)
        plt.figure(figsize=(10,6))
        nx.draw(self.g, pos, with_labels=True, node_color='skyblue', node_size=1200, font_size=10)
        # Draw edge labels (cost / latency)
        edge_labels = { (u,v): f"c={d.get('cost',1)}, l={d.get('latency',1.0)}ms" for u,v,d in self.g.edges(data=True)}
        nx.draw_networkx_edge_labels(self.g, pos, edge_labels=edge_labels, font_color='gray', font_size=8)
        plt.title("Network Topology")
        plt.tight_layout()
        if filename:
            plt.savefig(filename)
        if show:
            plt.show()
        plt.close()