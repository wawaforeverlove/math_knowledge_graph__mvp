import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

from core.visualizer import KnowledgeVisualizer
from pyvis.network import Network
from utils.config import DOMAIN_COLORS, HTML_FILES # ✅ 导入配置文件

class GradeSixVisualizer(KnowledgeVisualizer):
    def __init__(self, graph):
        super().__init__(graph)
        
        # --- 分段解释 1：继承与配置整合 ---
        # 之前我们在父类里定义了 self.colors，但现在我们有了更完善的 config.py
        # 这里直接使用配置文件里的全局颜色定义。
        # 这样做的好处：如果想把“奥数”的紫色换成“霸气金”，只需改 config.py，不用动这行代码。
        self.review_colors = DOMAIN_COLORS 

    def create_review_roadmap(self, output_path="review_roadmap.html"):
        """
        创建复习路线图 (按阶段分层展示)
        """
        net = Network(height="900px", width="100%", directed=True, layout=False, notebook=False)
        
        # --- 分段解释 2：定义复习阶段 ---
        # 这里定义了学习的顺序：代数基础 -> 几何进阶 -> 综合应用 -> 奥数
        # 这种分层对应了“打地基 -> 盖楼房 -> 装修 -> 升级”的过程
        phases = {
            "第一阶段：数与代数系统复习": ["NA1", "NA2", "NA3", "NA4"],
            "第二阶段：图形几何深化": ["GG1", "GG2"],
            "第三阶段：综合能力提升": ["CA1", "CA2"],
            "第四阶段：奥数思维启蒙": ["OM1", "OM2", "OM3"] # ✅ 奥数预备阶段
        }
        
        y_offset = 0 # 垂直坐标的起始点
        
        # --- 分段解释 3：分层布局算法 ---
        # PyVis 默认的力导向布局虽然好看，但容易乱。
        # 为了给小孩展示清晰的“路线图”，我们手动干预布局（固定 x, y 坐标）。
        # y_offset 控制每个阶段在垂直方向上的距离，让它们从上到下排列。
        
        for phase_name, nodes in phases.items():
            # 1. 添加“阶段标题”节点
            # 这是一个虚拟节点，用来把下面的知识点归拢在一起
            net.add_node(
                f"phase_{phase_name}", 
                label=phase_name, 
                color="#F39C12", # 橙色醒目，代表关卡
                shape="box",     # 方块形状
                size=30, 
                x=0,             # 水平居中
                y=y_offset,      # 垂直位置
                physics=False    # 物理引擎不移动它，把它作为锚点
            )
            
            # 2. 添加该阶段的具体“知识点”节点
            for i, node_id in enumerate(nodes):
                # --- 分段解释 4：健壮性检查 ---
                # 实际开发中，数据可能会有错漏。这里用 if 判断节点是否存在，
                # 防止因为某个 ID 写错了（比如写成了 "NA10" 但数据里没定义）导致程序崩溃。
                if node_id in self.graph.graph.nodes:
                    node_data = self.graph.graph.nodes[node_id]
                    
                    # --- 分段解释 5：动态颜色与形状 ---
                    # 从配置字典里找颜色。如果找不到（比如新增了没定义颜色的领域），就用灰色兜底。
                    color = self.review_colors.get(node_data['domain'], "#95A5A6")
                    
                    # 计算节点位置：
                    # x_offset: 水平方向，让节点左右散开 (-200, 0, 200)，避免挤成一团
                    # y_position: 垂直方向，放在阶段标题下方
                    x_offset = -200 + (i % 3) * 200 
                    y_position = y_offset - 200 - (i // 3) * 100
                    
                    net.add_node(
                        node_id, 
                        label=f"{node_id}\n{node_data['name']}", 
                        color=color,
                        size=20, 
                        x=x_offset, 
                        y=y_position,
                        physics=True, # 允许微调，但受大布局影响
                        title=f"备注: {node_data.get('note', '无')}" # ✅ 把备注做成鼠标悬停提示
                    )
                    
                    # 连线：把知识点连到阶段标题上
                    net.add_edge(f"phase_{phase_name}", node_id, color="#BDC3C7")
            
            # --- 分段解释 6：推进下一阶段 ---
            # 每处理完一个阶段，把 y 坐标向下移 400 像素，为下一阶段腾出空间
            y_offset -= 400
            
        # --- 分段解释 7：建立阶段间的逻辑流 ---
        # 虽然各个阶段分开了，但逻辑是连通的。
        # 我们用粗线连接各个“阶段标题”，暗示学习顺序。
        phase_keys = list(phases.keys())
        for i in range(len(phase_keys) - 1):
            current_phase_id = f"phase_{phase_keys[i]}"
            next_phase_id = f"phase_{phase_keys[i+1]}"
            net.add_edge(current_phase_id, next_phase_id, width=2, color="#34495E")
            
        # 生成 HTML 文件 (使用 save_graph 避免模板渲染错误)
        net.save_graph(output_path)
        return output_path

