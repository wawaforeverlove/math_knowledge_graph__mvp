import networkx as nx
from typing import List, Dict, TYPE_CHECKING

# ✅ 修正：导入到正确的文件路径
if TYPE_CHECKING:
    from modules.grade6_review.extended_graph import GradeSixReviewGraph

class LearningPathRecommender:
    def __init__(self, graph: 'GradeSixReviewGraph'):
        self.graph = graph
    
    def recommend_path(
        self, 
        start_node: str,
        target_node: str
    ) -> List[Dict[str, str]]:  # ✅ 修正：返回字典列表，不是字符串列表
        """推荐最短学习路径，并返回 enriched 的节点信息"""
        try:
            # 计算最短路径
            path = nx.shortest_path(self.graph.graph, start_node, target_node)
            # 返回丰富后的路径信息
            return self._enrich_path_info(path)
        except nx.NetworkXNoPath:
            return []  # 路径不通，返回空列表

    def _enrich_path_info(self, path: List[str]) -> List[Dict[str, str]]:
        """将节点ID列表转换为包含详细信息的字典列表"""
        enriched_path = []
        for node in path:
            enriched_path.append({
                "id": node,
                "name": self.graph.graph.nodes[node]['name'],
                "type": self.graph.graph.nodes[node].get('domain', '基础')
            })
        return enriched_path
