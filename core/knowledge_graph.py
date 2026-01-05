import networkx as nx

class MathKnowledgeGraph:
    def __init__(self):
        self.graph = nx.DiGraph()
        self.load_curriculum_data()

    def load_curriculum_data(self):
        """加载基础课程数据结构"""
        self.curriculum = {
            "数与代数": [
                {"id": "N1", "name": "20以内数的认识", "level": 1, "prerequisites": []},
                {"id": "N2", "name": "100以内数的认识", "level": 1, "prerequisites": ["N1"]},
                {"id": "N3", "name": "加减法运算", "level": 1, "prerequisites": ["N1", "N2"]},
                {"id": "N4", "name": "乘除法初步", "level": 2, "prerequisites": ["N3"]},
                {"id": "N5", "name": "分数初步", "level": 3, "prerequisites": ["N4"]},
                {"id": "N6", "name": "小数初步", "level": 3, "prerequisites": ["N4"]},
            ],
            "图形与几何": [
                {"id": "G1", "name": "基本图形认知", "level": 1, "prerequisites": []},
                {"id": "G2", "name": "长度与测量", "level": 2, "prerequisites": ["G1"]},
                {"id": "G3", "name": "面积与周长", "level": 3, "prerequisites": ["G2", "N4"]},
            ]
        }
    
    def build_graph(self):
        """构建基础图谱"""
        for domain, topics in self.curriculum.items():
            for topic in topics:
                self.graph.add_node(
                    topic["id"],
                    name=topic["name"],
                    domain=domain,
                    level=topic["level"],
                    mastered=False
                )
                for prereq in topic["prerequisites"]:
                    self.graph.add_edge(prereq, topic["id"], relation="prerequisite")
        self.graph.add_edge("N5", "G3", relation="applies_to")
