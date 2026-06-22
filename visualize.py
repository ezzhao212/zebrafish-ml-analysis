import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

# 1. 读取数据 + 训练模型（和之前一样）
df = pd.read_csv("zebrafish_data.csv")
X = df[["心率_次/分", "游动距离_mm", "存活率_%", "荧光强度", "孵化时间_h", "畸形率_%"]]
y = df["实验组别"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = RandomForestClassifier()
model.fit(X_train, y_train)

# 2. 颜色映射
color_map = {"对照组": "#4CAF50", "低剂量组": "#FF9800", "高剂量组": "#F44336"}

# 3. 画图：用心率 vs 游动距离 展示分组
fig, axes = plt.subplots(1, 2, figsize=(14, 6))
fig.suptitle("Zebrafish Classification Results", fontsize=15, fontweight="bold")

for ax, (x_col, y_col) in zip(axes, [
    ("心率_次/分", "游动距离_mm"),
    ("存活率_%", "畸形率_%")
]):
    for group in ["对照组", "低剂量组", "高剂量组"]:
        subset = df[df["实验组别"] == group]
        ax.scatter(subset[x_col], subset[y_col],
                   c=color_map[group], alpha=0.7, s=60, edgecolors='white', linewidth=0.5)

    # 标出测试集里预测错误的点
    y_pred = model.predict(X_test)
    wrong = X_test[y_pred != y_test]
    if len(wrong) > 0:
        ax.scatter(wrong[x_col], wrong[y_col],
                   c='black', marker='x', s=150, linewidths=2.5, label='预测错误', zorder=5)

    ax.set_xlabel(x_col, fontsize=11)
    ax.set_ylabel(y_col, fontsize=11)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.grid(alpha=0.3, linestyle='--')

# 4. 图例
patches = [mpatches.Patch(color=c, label=g) for g, c in color_map.items()]
patches.append(plt.Line2D([0], [0], marker='x', color='black',
               markersize=10, linewidth=0, label='预测错误'))
axes[1].legend(handles=patches, loc='upper right')

plt.rcParams['font.sans-serif'] = ['Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False
plt.tight_layout()
plt.savefig("classification_result.png", dpi=150, bbox_inches='tight')
print("图表已保存：classification_result.png")
plt.show()