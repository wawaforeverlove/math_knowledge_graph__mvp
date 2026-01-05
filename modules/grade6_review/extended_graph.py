import sys
import os

# 确保能找到父级目录的 core 模块
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

from core.knowledge_graph import MathKnowledgeGraph
import networkx as nx

class GradeSixReviewGraph(MathKnowledgeGraph):
    def __init__(self):
        # 调用父类初始化，先加载基础的小学数学图谱
        super().__init__()
        
        # 定义六年级及奥数预备的扩展课程数据
        self.extended_curriculum = {
            "数与代数进阶": [
                {
                    "id": "NA1", 
                    "name": "分数四则混合运算", 
                    "level": 4,
                    "prerequisites": ["N5", "N6"], # 依赖：分数初步、小数初步
                    "keywords": ["通分", "约分", "运算顺序"]
                },
                {
                    "id": "NA2", 
                    "name": "百分数的应用", 
                    "level": 4,
                    "prerequisites": ["NA1", "N6"],
                    "keywords": ["利率", "折扣", "增长率"]
                },
                {
                    "id": "NA3", 
                    "name": "比例与正反比例", 
                    "level": 5,
                    "prerequisites": ["NA1", "NA2"],
                    "keywords": ["比例尺", "正比例", "反比例"]
                },
                {
                    "id": "NA4", 
                    "name": "简易方程", 
                    "level": 5,
                    "prerequisites": ["N3", "NA1"], # 依赖：加减法、分数运算
                    "keywords": ["方程", "未知数", "等式性质"]
                }
            ],
            "图形与几何深化": [
                {
                    "id": "GG1",
                    "name": "圆与扇形",
                    "level": 5,
                    "prerequisites": ["G3"], # 依赖：面积与周长
                    "keywords": ["圆周率", "圆的周长", "圆的面积"]
                },
                {
                    "id": "GG2",
                    "name": "立体图形的表面积与体积",
                    "level": 6,
                    "prerequisites": ["G3", "GG1"],
                    "keywords": ["长方体", "正方体", "圆柱", "圆锥"]
                }
            ],
            "综合应用": [
                {
                    "id": "CA1",
                    "name": "分数百分数应用题",
                    "level": 6,
                    "prerequisites": ["NA1", "NA2", "NA4"],
                    "keywords": ["浓度问题", "利润问题", "工程问题"]
                },
                {
                    "id": "CA2",
                    "name": "行程问题综合",
                    "level": 6,
                    "prerequisites": ["NA3", "NA4"],
                    "keywords": ["相遇问题", "追及问题", "流水行船"]
                }
            ],
            # >>> 新增：奥数思维启蒙 (进阶目标) <<<
            "奥数思维启蒙": [
                {
                    "id": "OM1", 
                    "name": "数论基础 (整除、质合数)", 
                    "level": 7, 
                    "prerequisites": ["N3", "N4"], 
                    "note": "奥数入门，依赖极强的除法试商能力"
                },
                {
                    "id": "OM2", 
                    "name": "几何模型 (鸟头、蝴蝶)", 
                    "level": 7, 
                    "prerequisites": ["GG1", "GG2"], 
                    "note": "五年级/六年级奥数重点"
                },
                {
                    "id": "OM3", 
                    "name": "工程与浓度进阶", 
                    "level": 7, 
                    "prerequisites": ["NA1", "CA1"], 
                    "note": "分数的高级应用与抽象思维"
                }
            ]
        }

    def build_review_graph(self):
        """
        构建完整的复习图谱：
        1. 基础图谱 (父类)
        2. 六年级进阶
        3. 奥数预备
        """
        # 1. 先构建基础图谱 (这会包含 N1-N6, G1-G3 等节点)
        self.build_graph()
        
        # 2. 添加六年级及奥数扩展节点
        for domain, topics in self.extended_curriculum.items():
            for topic in topics:
                self.graph.add_node(
                    topic["id"],
                    name=topic["name"],
                    domain=domain,
                    level=topic["level"],
                    mastered=False,
                    is_review=True, # 标记为复习/进阶知识点
                    keywords=topic.get("keywords", []),
                    note=topic.get("note", "")
                )
                
                # 3. 添加先修关系边
                for prereq in topic["prerequisites"]:
                    # 确保先修节点存在（可能在父类，也可能在扩展类）
                    if prereq in self.graph.nodes:
                        self.graph.add_edge(
                            prereq, 
                            topic["id"], 
                            relation="prerequisite",
                            weight=1.0
                        )
        
        # 4. 建立跨模块的强关联 (模拟知识迁移)
        # 比如比例(NA3)常用于图形缩放(GG1)
        if "NA3" in self.graph.nodes and "GG1" in self.graph.nodes:
            self.graph.add_edge("NA3", "GG1", relation="applies_to", weight=0.8)
        
        # 方程(NA4)是解应用题(CA1, CA2)的通用工具
        if "NA4" in self.graph.nodes:
            for app_topic in ["CA1", "CA2"]:
                if app_topic in self.graph.nodes:
                    self.graph.add_edge("NA4", app_topic, relation="solves", weight=0.9)
        
        print(f"图谱构建完成！总节点数: {len(self.graph.nodes)}, 总边数: {len(self.graph.edges)}")
