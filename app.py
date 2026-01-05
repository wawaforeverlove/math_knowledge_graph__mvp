import streamlit as st
import streamlit.components.v1 as components
import os
import sys

# --- 分段解释 1：导入与路径设置 ---
# 这里把我们在各个模块里精心编写的“组件”全部汇聚到主程序里。
# 就像把发动机、轮子和方向盘组装到汽车底盘上一样。
# 使用 utils.config 里的全局配置，保证页面风格统一。
from utils.config import PAGE_CONFIG, WEAKNESS_MAPPING, HTML_FILES
from modules.grade6_review import (
    GradeSixReviewGraph, 
    GradeSixVisualizer, 
    GradeSixReviewRecommender
)

# --- 分段解释 2：页面初始化 ---
# 这里的设置决定了邻居小孩打开网页时看到的第一眼。
# 设置为 wide (宽屏) 是为了让知识图谱展示得更清晰，不被侧边栏挤得太窄。
st.set_page_config(**PAGE_CONFIG)

# --- 分段解释 3：资源缓存 (性能优化) ---
# @st.cache_resource 装饰器是 Streamlit 的神器。
# 它的意思是：如果数据没变，就把“构建好的图谱”存在内存里，别每次点按钮都重新跑一遍。
# 这对于 NetworkX 这种计算量稍大的操作至关重要，能保证操作“丝般顺滑”。
@st.cache_resource
def load_system():
    graph = GradeSixReviewGraph()
    graph.build_review_graph()
    visualizer = GradeSixVisualizer(graph)
    recommender = GradeSixReviewRecommender(graph)
    return graph, visualizer, recommender

# 加载系统
graph, visualizer, recommender = load_system()

# ==================== 界面开始 ====================

st.title("🎓 小学数学智能复习助手")
st.markdown("---")

# ==================== 侧边栏：用户画像 ====================
with st.sidebar:
    st.header("👋 学生画像")
    
    # 1. 策略选择
    # 这里对应了 recommender.py 里定义的策略字典
    strategy = st.selectbox(
        "选择复习策略",
        options=["weakness_focused", "exam_preparation", "olympiad_intro"],
        format_func=lambda x: {
            "weakness_focused": "🔧 弱项突破 (查漏补缺)",
            "exam_preparation": "📝 考试冲刺 (全面复习)",
            "olympiad_intro": "🚀 奥数启程 (思维进阶)"
        }.get(x, x)
    )
    
    # 2. 薄弱点选择 (只在弱项突破模式下有效)
    # --- 生活化解释 ---
    # 这里是家长/老师的诊断环节。你观察孩子哪里不会，就在这里勾选。
    # 系统会在后台把“分数运算”翻译成计算机能懂的 "NA1"，并触发回溯算法。
    weaknesses = []
    if strategy == "weakness_focused":
        weaknesses = st.multiselect(
            "哪些知识掌握得不好？(多选)",
            options=list(WEAKNESS_MAPPING.keys()),
            format_func=lambda x: x, # 显示中文
            default=["分数运算", "简易方程"]
        )
    
    # 3. 时间投入
    available_days = st.slider("计划投入复习天数", 1, 90, 30)
    
    st.markdown("---")
    st.info(f"💡 当前模式：{strategy}")

# ==================== 主界面：可视化与结果 ====================

col1, col2 = st.columns([3, 2])

with col1:
    st.subheader("🗺️ 知识全景地图 (四阶段路线)")
    
    # --- 分段解释 4：图谱展示逻辑 ---
    # 我们在 visualizer 里生成的 HTML 文件是静态的。
    # 这里加一个判断：如果 HTML 文件不存在（比如第一次运行），就先生成一下。
    # 这样既保证了速度（直接读文件），又保证了不报错（文件丢失则自动重绘）。
    html_path = HTML_FILES.get("base_graph", "outputs/knowledge_graph.html")
    
    if not os.path.exists(html_path):
        with st.spinner("正在绘制作战地图..."):
            os.makedirs(os.path.dirname(html_path), exist_ok=True)
            visualizer.create_review_roadmap(html_path)
    
    # 读取并展示 HTML
    with open(html_path, 'r', encoding='utf-8') as f:
        source_code = f.read()
        components.html(source_code, height=1000, scrolling=True)
    
    st.caption("🖱️ 提示：鼠标滚轮缩放，拖拽节点移动，点击节点查看备注。")

with col2:
    st.subheader("📋 专属复习计划")
    
    # --- 分段解释 5：推荐逻辑触发 ---
    # 当你点击按钮时，系统就会调用那个“聪明的大脑”进行计算。
    if st.button("✨ 生成我的计划", type="primary"):
        # 构造学生档案对象
        student_profile = {
            "weaknesses": [WEAKNESS_MAPPING[w] for w in weaknesses], # 中文转ID
            "available_days": available_days
        }
        
        with st.spinner("AI 正在为你规划最优路径..."):
            plan = recommender.generate_review_plan(student_profile, strategy)
        
        # 展示结果
        st.success("计划生成成功！")
        
        # 简单的展示逻辑
        if strategy == "olympiad_intro":
            st.markdown(f"**策略说明：** {plan['description']}")
            for step in plan['learning_path']:
                with st.expander(f"第 {step['step']} 步: {step['name']}"):
                    st.write(f"类型: {step['type']}")
                    st.write(f"ID: {step['id']}")
        
        elif strategy == "weakness_focused":
            st.write(f"**针对薄弱点：** {', '.join(weaknesses)}")
            st.write(f"**核心逻辑：** 回溯根源，打好地基。")
            for day, task in plan['schedule'].items():
                with st.expander(f"{day} - {task['任务类型']}"):
                    st.write(f"知识点: {', '.join(task['知识点名称'])}")
                    st.info(f"建议: {task['建议']}")
                    
        else:
            # 考试模式等其他展示
            st.json(plan)

    st.divider()
    
    # --- 分段解释 6：生活化的小贴士 ---
    # 这部分不涉及代码逻辑，只是为了让你在辅导孩子时更有话术。
    # 你可以把这里当成你的“电子教案备注”。
    if strategy == "olympiad_intro":
        st.warning("💡 老师提示：奥数入门切忌急躁。请重点关注前三步的基础知识点是否真的理解，而不是死记硬背公式。")
    elif strategy == "weakness_focused":
        st.info("💡 老师提示：如果孩子对某个知识点完全没印象，说明之前的“地基”没打好，不要责怪孩子笨，顺着图谱往下找源头即可。")

