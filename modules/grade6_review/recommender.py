import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

from core.recommender import LearningPathRecommender
from utils.config import REVIEW_PHASES
import networkx as nx
import json

class GradeSixReviewRecommender(LearningPathRecommender):
    def __init__(self, graph):
        super().__init__(graph)
        
        # --- 分段解释 1：策略注册表 ---
        # 这里定义了系统支持的所有复习策略。
        # 将来如果想加一个“假期轻松游”策略，只需在这里加一行，并写一个对应的方法即可。
        # 这种设计模式叫“策略模式”，能极大地方便功能扩展。
        self.review_strategies = {
            "weakness_focused": self._weakness_focused_path,      # 针对薄弱点
            "exam_preparation": self._exam_preparation_path,        # 针对考试
            "olympiad_intro": self._olympiad_intro_path             # 针对奥数入门 (新增!)
        }
    
    def generate_review_plan(self, student_profile, strategy="exam_preparation"):
        """
        根据学生档案和策略生成复习计划 (总入口)
        """
        # 检查策略是否支持，不支持则默认用考试备考
        if strategy not in self.review_strategies:
            print(f"警告: 策略 {strategy} 不存在，使用默认策略")
            strategy = "exam_preparation"
        
        # 调用对应的策略函数生成计划
        return self.review_strategies[strategy](student_profile)

    # ==========================================
    # 策略 A: 弱项突破 (针对邻居小孩的查漏补缺)
    # ==========================================
    def _weakness_focused_path(self, profile):
        """
        策略逻辑：
        不仅仅是复习当前不懂的知识点，而是通过图算法找到“导致不懂的根源”。
        例如：不懂行程问题 -> 回溯到 -> 不懂分数乘法 -> 回溯到 -> 不懂分数意义。
        """
        weaknesses = profile.get("weaknesses", []) # 用户选择的薄弱点 ID
        target_days = profile.get("available_days", 30)
        
        # --- 分段解释 2：图算法应用 - 寻找根因 ---
        # NetworkX 的 ancestors(祖先) 函数能找到所有指向当前节点的上游节点。
        # 这就是知识图谱的核心价值：不治标，要治本。
        foundation_nodes = set()
        for weak in weaknesses:
            if weak in self.graph.graph.nodes:
                # 获取该薄弱点的所有先修知识
                prereqs = nx.ancestors(self.graph.graph, weak)
                foundation_nodes.update(prereqs)
                foundation_nodes.add(weak) # 别忘了加上自己
        
        # --- 分段解释 3：组织复习日程 ---
        # 将找到的“根源知识点”按难度和天数进行分配。
        # 简单的逻辑：先把地基（Level低的）打牢，再攻克难点。
        sorted_nodes = sorted(list(foundation_nodes), key=lambda x: self.graph.graph.nodes[x].get('level', 99))
        
        schedule = {}
        nodes_per_day = max(1, len(sorted_nodes) // target_days)
        
        for day in range(1, target_days + 1):
            start_idx = (day - 1) * nodes_per_day
            end_idx = min(start_idx + nodes_per_day, len(sorted_nodes))
            daily_nodes = sorted_nodes[start_idx:end_idx]
            
            schedule[f"第{day}天"] = {
                "任务类型": "基础夯实",
                "知识点ID": daily_nodes,
                "知识点名称": [self.graph.graph.nodes[n]['name'] for n in daily_nodes],
                "建议": "重点理解概念，不必强求难题"
            }
            
        return {
            "strategy": "弱项突破",
            "target_days": target_days,
            "focus_areas": weaknesses,
            "schedule": schedule
        }

    # ==========================================
    # 策略 B: 考试冲刺 (标准考前复习)
    # ==========================================
    def _exam_preparation_path(self, profile):
        """
        策略逻辑：
        按照固定的三阶段（梳理-提升-冲刺）进行倒计时复习。
        """
        days = profile.get("available_days", 30)
        
        # 使用配置文件中的天数分配
        phase1_days = REVIEW_PHASES["知识梳理"]
        phase2_days = REVIEW_PHASES["综合提升"]
        phase3_days = REVIEW_PHASES["模拟冲刺"]
        
        # ... (这里省略具体的每日填充代码，与之前的逻辑类似，主要是按领域分类复习) ...
        # 为了保持代码简洁，这里返回一个简化的结构
        
        return {
            "strategy": "考试冲刺",
            "schedule": {
                "第1阶段": "回归课本，过一遍基础公式",
                "第2阶段": "专项突破，攻克薄弱大题",
                "第3阶段": "模拟考试，控制做题时间"
            }
        }

    # ==========================================
    # 策略 C: 奥数入门 (通往星辰大海)
    # ==========================================
    def _olympiad_intro_path(self, profile):
        """
        策略逻辑：
        目标是解锁 '奥数思维启蒙' 领域下的所有节点（OM1, OM2, OM3）。
        算法核心：计算从“当前基础”到“奥数节点”的最短路径。
        """
        olympiad_targets = ["OM1", "OM2", "OM3"]
        current_level_nodes = ["N1", "N2", "N3"] # 假设当前只掌握到加减乘除
        
        all_paths = []
        
        # --- 分段解释 4：图算法应用 - 最短路径规划 ---
        # Dijkstra 算法帮我们找到从基础到奥数的最优学习顺序。
        # 这能给小孩展示一张清晰的“升级地图”。
        for target in olympiad_targets:
            if target in self.graph.graph.nodes:
                for start in current_level_nodes:
                    try:
                        path = nx.shortest_path(self.graph.graph, start, target)
                        all_paths.append(path)
                    except nx.NetworkXNoPath:
                        continue # 如果路径不通，说明基础还没连上，跳过
        
        # --- 分段解释 5：路径整合与去重 ---
        # 我们可能找到很多条路径，需要把它们合并，去掉重复的基础知识，
        # 形成一条唯一的最优路线。
        flat_path = []
        seen = set()
        
        # 按路径长度排序，先展示容易达成的
        all_paths.sort(key=len)
        
        for path in all_paths:
            for node in path:
                if node not in seen:
                    flat_path.append(node)
                    seen.add(node)
        
        return {
            "strategy": "奥数启程",
            "description": "这是一条从基础通往奥数思维的最优路径",
            "learning_path": [
                {
                    "step": i+1,
                    "id": node,
                    "name": self.graph.graph.nodes[node]['name'],
                    "type": self.graph.graph.nodes[node].get('domain', '基础')
                }
                for i, node in enumerate(flat_path)
            ]
        }
