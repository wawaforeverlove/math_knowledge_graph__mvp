from pyvis.network import Network

class KnowledgeVisualizer:
    def __init__(self, graph):
        self.graph = graph
        self.colors = {"数与代数": "#FF6B6B", "图形与几何": "#4ECDC4", "统计与概率": "#45B7D1"}
    
    def create_interactive_web(self, output_path="knowledge_graph.html"):
        """生成通用交互图谱"""
        net = Network(height="750px", width="100%", bgcolor="#ffffff")
        for node in self.graph.nodes():
            domain = self.graph.nodes[node]["domain"]
            mastered = self.graph.nodes[node].get("mastered", False)
            level = self.graph.nodes[node].get("level", 1)
            
            net.add_node(
                node, label=f"{node}\n{self.graph.nodes[node]['name']}",
                color=self.colors.get(domain, "#95A5A6"),
                size=20 + level * 5,
                shape="dot" if not mastered else "star",
                title=f"状态: {'已掌握' if mastered else '待学习'}"
            )
        for edge in self.graph.edges():
            net.add_edge(edge[0], edge[1], title=self.graph.edges[edge].get("relation", ""))
        net.show(output_path)
        return output_path
