import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

# 1. 读取数据 + 训练模型
df = pd.read_csv("zebrafish_data.csv")
X = df[["心率_次/分", "游动距离_mm", "存活率_%", "荧光强度", "孵化时间_h", "畸形率_%"]]
y = df["实验组别"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 2. 提取特征重要性
features = X.columns
importances = model.feature_importances_

# 排序
sorted_idx = importances.argsort()[::-1]
sorted_features = [features[i] for i in sorted_idx]
sorted_importances = importances[sorted_idx]

# 3. 打印结果
print("=" * 40)
print(f"{'指标':<15} {'重要性':>8}  {'可视化'}")
print("=" * 40)
for f, imp in zip(sorted_features, sorted_importances):
    bar = "█" * int(imp * 100)
    print(f"{f:<15} {imp:>8.2%}  {bar}")
print("=" * 40)

# 4. 画图
colors = ['#E53935' if i == 0 else '#42A5F5' for i in range(len(sorted_features))]

fig, ax = plt.subplots(figsize=(9, 5))
fig.patch.set_facecolor('#F8F9FA')
ax.set_facecolor('#F8F9FA')

bars = ax.barh(sorted_features[::-1], sorted_importances[::-1],
               color=colors[::-1], edgecolor='white', linewidth=1.5)

# 每个柱子加数字
for bar, val in zip(bars, sorted_importances[::-1]):
    ax.text(bar.get_width() + 0.005, bar.get_y() + bar.get_height()/2,
            f'{val:.1%}', va='center', fontsize=10, fontweight='bold', color='#333')

ax.set_xlabel("Feature Importance", fontsize=11)
ax.set_title("Which Feature Matters Most?\n(Random Forest Feature Importance)",
             fontsize=13, fontweight='bold', pad=12)
ax.set_xlim(0, max(sorted_importances) * 1.25)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.grid(axis='x', alpha=0.3, linestyle='--')

plt.rcParams['font.sans-serif'] = ['Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False
plt.tight_layout()
plt.savefig("feature_importance.png", dpi=150, bbox_inches='tight')
print("\n图已保存：feature_importance.png")
plt.show()