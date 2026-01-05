# 为了让主程序能跑通，提供一个模拟的试卷生成器
def generate_test_paper(test_type, weak_nodes):
    """模拟生成试卷逻辑"""
    return {
        "type": test_type,
        "questions": [
            {"type": "选择题", "content": "题目示例：计算 1/2 + 1/3 = ?", "options": ["2/5", "5/6", "1/5"], "score": 5},
            {"type": "应用题", "content": "题目示例：一个圆的半径是3cm，面积是多少？", "score": 10}
        ]
    }
