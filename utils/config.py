# utils/config.py

import os

# ================================
# 1. 页面全局配置
# ================================
PAGE_CONFIG = {
    "page_title": "小学数学智能复习系统",
    "page_icon": "🎓",
    "layout": "wide",
    "initial_sidebar_state": "expanded"
}

# ================================
# 2. 可视化风格配置 (给孩子的界面要鲜艳、友好)
# ================================
# 通用颜色
DOMAIN_COLORS = {
    "数与代数": "#FF6B6B",      # 红色系
    "图形与几何": "#4ECDC4",    # 青色系
    "统计与概率": "#45B7D1",    # 蓝色系
    "数与代数进阶": "#E74C3C",  # 深红
    "图形与几何深化": "#3498DB",# 深蓝
    "综合应用": "#2ECC71",      # 绿色
    "奥数思维启蒙": "#9B59B6"   # 紫色 (神秘感)
}

# 节点形状与大小规则
NODE_SHAPE = {
    "normal": "dot",      # 普通知识点
    "mastered": "star",   # 已掌握 (星星奖励)
    "exam_target": "diamond" # 考试重点
}

# ================================
# 3. 六年级复习策略配置
# ================================
# 复习阶段的默认天数分配
REVIEW_PHASES = {
    "知识梳理": 10,
    "综合提升": 10,
    "模拟冲刺": 10
}

# 薄弱知识点映射 (侧边栏显示用中文，后台用ID)
WEAKNESS_MAPPING = {
    "分数运算": "NA1",
    "百分数应用": "NA2",
    "比例问题": "NA3",
    "简易方程": "NA4",
    "圆的周长面积": "GG1",
    "立体图形": "GG2",
    "行程问题": "CA2",
    "统计图表": "SP1"
}

# ================================
# 4. 文件路径配置
# ================================
# 动态获取当前项目根目录
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")
# 确保输出目录存在
os.makedirs(OUTPUT_DIR, exist_ok=True)

HTML_FILES = {
    "base_graph": os.path.join(OUTPUT_DIR, "knowledge_graph.html"),
    "review_roadmap": os.path.join(OUTPUT_DIR, "review_roadmap.html"),
    "concept_mindmap": os.path.join(OUTPUT_DIR, "concept_mindmap.html")
}
