import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

fig, axes = plt.subplots(1, 2, figsize=(16, 7))
fig.patch.set_facecolor('#F8F9FA')

# ============ 左图：5折交叉验证 ============
ax1 = axes[0]
ax1.set_facecolor('#F8F9FA')
ax1.set_title("5-Fold Cross Validation", fontsize=14, fontweight='bold', pad=15)

colors_fold = ['#E3F2FD', '#E8F5E9', '#FFF3E0', '#FCE4EC', '#F3E5F5']
train_color = '#90CAF9'
test_color  = '#EF9A9A'

for fold in range(5):
    for block in range(5):
        if block == fold:
            c = test_color
            label = 'Test'
        else:
            c = train_color
            label = 'Train'
        rect = plt.Rectangle((block * 1.1, 4 - fold * 1.1), 1, 0.85,
                              facecolor=c, edgecolor='white', linewidth=2)
        ax1.add_patch(rect)
        ax1.text(block * 1.1 + 0.5, 4 - fold * 1.1 + 0.42,
                 label, ha='center', va='center', fontsize=8,
                 color='white', fontweight='bold')

    ax1.text(5.7, 4 - fold * 1.1 + 0.42,
             f'Fold {fold+1}', va='center', fontsize=10, color='#555')

ax1.set_xlim(-0.3, 7)
ax1.set_ylim(-0.3, 5.2)
ax1.axis('off')

train_patch = mpatches.Patch(color=train_color, label='Training Set (80%)')
test_patch  = mpatches.Patch(color=test_color,  label='Test Set (20%)')
ax1.legend(handles=[train_patch, test_patch], loc='lower center',
           fontsize=10, framealpha=0.9)

ax1.text(2.7, 5.0, '100 samples split into 5 equal folds',
         ha='center', fontsize=10, color='#777')

# ============ 右图：四种算法原理示意 ============
ax2 = axes[1]
ax2.set_facecolor('#F8F9FA')
ax2.set_title("How 4 Algorithms Work", fontsize=14, fontweight='bold', pad=15)
ax2.set_xlim(0, 10)
ax2.set_ylim(0, 10)
ax2.axis('off')

np.random.seed(42)

def make_points(cx, cy, n=12):
    a = np.random.normal(cx-0.5, 0.5, n)
    b = np.random.normal(cy+0.5, 0.5, n)
    c = np.random.normal(cx+0.5, 0.5, n)
    d = np.random.normal(cy-0.5, 0.5, n)
    return a, b, c, d

panels = [
    (0.3, 5.5, "Logistic Regression", "Finds a straight line\nto separate groups"),
    (5.3, 5.5, "SVM", "Finds the widest margin\nbetween groups"),
    (0.3, 0.5, "Random Forest", "Many decision trees\nvote together"),
    (5.3, 0.5, "KNN", "Looks at K nearest\nneighbors to decide"),
]

for (px, py, title, desc) in panels:
    # 画小面板背景
    bg = plt.Rectangle((px, py), 4.5, 4.2, facecolor='white',
                        edgecolor='#DDD', linewidth=1.5, zorder=1)
    ax2.add_patch(bg)

    # 标题
    ax2.text(px+2.25, py+3.85, title, ha='center', va='center',
             fontsize=10, fontweight='bold', color='#2C3E50', zorder=3)

    # 散点
    np.random.seed(hash(title) % 100)
    x1 = np.random.normal(px+1.3, 0.4, 8)
    y1 = np.random.normal(py+2.5, 0.5, 8)
    x2 = np.random.normal(px+3.2, 0.4, 8)
    y2 = np.random.normal(py+2.5, 0.5, 8)

    ax2.scatter(x1, y1, c='#4CAF50', s=25, zorder=4, alpha=0.85)
    ax2.scatter(x2, y2, c='#F44336', s=25, zorder=4, alpha=0.85)

    # 各算法特征线
    if title == "Logistic Regression":
        ax2.plot([px+2.25, px+2.25], [py+1.2, py+3.6],
                 color='#2196F3', linewidth=2.5, zorder=3)

    elif title == "SVM":
        ax2.plot([px+2.25, px+2.25], [py+1.2, py+3.6],
                 color='#2196F3', linewidth=2.5, zorder=3)
        ax2.plot([px+1.85, px+1.85], [py+1.2, py+3.6],
                 color='#2196F3', linewidth=1, linestyle='--', zorder=3, alpha=0.6)
        ax2.plot([px+2.65, px+2.65], [py+1.2, py+3.6],
                 color='#2196F3', linewidth=1, linestyle='--', zorder=3, alpha=0.6)
        ax2.annotate('', xy=(px+2.65, py+2.4), xytext=(px+1.85, py+2.4),
                     arrowprops=dict(arrowstyle='<->', color='#FF9800', lw=1.5))
        ax2.text(px+2.25, py+2.2, 'margin', ha='center', fontsize=7,
                 color='#FF9800', zorder=5)

    elif title == "Random Forest":
        for i, xoff in enumerate([0.5, 1.5, 2.5]):
            rect = plt.Rectangle((px+xoff+0.2, py+1.3), 0.7, 1.6,
                                  facecolor='#E3F2FD', edgecolor='#90CAF9',
                                  linewidth=1, zorder=3)
            ax2.add_patch(rect)
            ax2.text(px+xoff+0.55, py+2.1, f'Tree\n{i+1}',
                     ha='center', va='center', fontsize=7,
                     color='#1565C0', zorder=4)
        ax2.annotate('', xy=(px+2.25, py+1.1), xytext=(px+2.25, py+1.3),
                     arrowprops=dict(arrowstyle='->', color='#555', lw=1.5))
        ax2.text(px+2.25, py+0.85, 'Vote → Result',
                 ha='center', fontsize=8, color='#555', zorder=4)

    elif title == "KNN":
        # 标一个新点
        ax2.scatter([px+2.25], [py+2.5], c='#FF9800', s=80,
                    marker='*', zorder=5)
        # 画圆圈
        circle = plt.Circle((px+2.25, py+2.5), 0.75,
                             fill=False, edgecolor='#FF9800',
                             linewidth=1.5, linestyle='--', zorder=3)
        ax2.add_patch(circle)
        ax2.text(px+2.25, py+1.0, '★ = new sample\nCircle = K neighbors',
                 ha='center', fontsize=7.5, color='#555', zorder=4)

    # 描述文字
    ax2.text(px+2.25, py+0.25, desc, ha='center', va='center',
             fontsize=8, color='#666', zorder=3,
             style='italic')

plt.tight_layout(pad=2)
plt.savefig("concepts.png", dpi=150, bbox_inches='tight', facecolor='#F8F9FA')
print("图已保存：concepts.png")
plt.show()