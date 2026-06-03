\"\"\"结果可视化工具。\"\"\"
import matplotlib.pyplot as plt
import numpy as np
from typing import Dict, List


def plot_comparison(
    results: Dict[str, Dict[str, float]],
    metric: str = "accuracy",
    title: str = "Memory System Comparison",
    sort: bool = True,
) -> None:
    \"\"\"绘制多个 memory 系统的对比柱状图。

    Args:
        results: {系统名: {指标名: 值}}
        metric: 要展示的指标
        title: 图表标题
        sort: 是否按值降序排列
    \"\"\"
    items = list(results.items())
    if sort:
        items.sort(key=lambda x: x[1].get(metric, 0), reverse=True)

    names = [item[0] for item in items]
    values = [item[1].get(metric, 0) for item in items]

    plt.figure(figsize=(10, 6))
    bars = plt.bar(names, values, color=plt.cm.viridis(np.linspace(0.2, 0.8, len(names))))
    plt.title(title)
    plt.ylabel(metric)
    plt.xticks(rotation=45, ha="right")

    for bar, val in zip(bars, values):
        plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.01,
                 f"{val:.2f}", ha="center", va="bottom", fontsize=9)

    plt.tight_layout()
    plt.show()
