import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt

# 1. 读取数据
df = pd.read_csv("zebrafish_data.csv")
X = df[["心率_次/分", "游动距离_mm", "存活率_%", "荧光强度", "孵化时间_h", "畸形率_%"]]
y = df["实验组别"]

# 2. 数据标准化（某些模型必须）
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# 3. 定义4种模型
models = {
    "随机森林 RandomForest":   RandomForestClassifier(random_state=42),
    "逻辑回归 LogisticRegression": LogisticRegression(max_iter=1000),
    "支持向量机 SVM":          SVC(),
    "K近邻 KNN":              KNeighborsClassifier(),
}

# 4. 交叉验证对比（比单次分割更可靠）
print("=" * 50)
print(f"{'模型':<30} {'平均准确率':>8}  {'标准差':>6}")
print("=" * 50)

results = {}
for name, model in models.items():
    scores = cross_val_score(model, X_scaled, y, cv=5)
    results[name] = scores.mean()
    print(f"{name:<30} {scores.mean():.2%}  ±{scores.std():.2%}")

print("=" * 50)
best = max(results, key=results.get)
print(f"\n最佳模型：{best}  ({results[best]:.2%})")

# 5. 画对比图
plt.figure(figsize=(10, 5))
colors = ['#4CAF50', '#2196F3', '#FF9800', '#E91E63']
bars = plt.bar(results.keys(), results.values(), color=colors, alpha=0.8, edgecolor='white')

for bar, val in zip(bars, results.values()):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.005,
             f'{val:.1%}', ha='center', fontsize=11, fontweight='bold')

plt.rcParams['font.sans-serif'] = ['Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False
plt.ylim(0.8, 1.05)
plt.title("Model Accuracy Comparison", fontsize=14, fontweight='bold')
plt.ylabel("Accuracy (5-fold CV)")
plt.xticks(rotation=15, ha='right')
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig("model_comparison.png", dpi=150)
print("\n图表已保存：model_comparison.png")
plt.show()