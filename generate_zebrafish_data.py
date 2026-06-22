import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from matplotlib import rcParams

# 设置中文字体
rcParams['font.sans-serif'] = ['DejaVu Sans']
rcParams['axes.unicode_minus'] = False

np.random.seed(42)
n = 100

# 生成模拟数据
groups = ['对照组'] * 30 + ['低剂量组'] * 30 + ['高剂量组'] * 40
group_codes = [0] * 30 + [1] * 30 + [2] * 40

data = {
    '样本ID': [f'ZF_{i+1:03d}' for i in range(n)],
    '实验组别': groups,
    '心率_次/分': (
        list(np.random.normal(150, 10, 30).astype(int)) +
        list(np.random.normal(135, 12, 30).astype(int)) +
        list(np.random.normal(115, 15, 40).astype(int))
    ),
    '游动距离_mm': (
        list(np.random.normal(800, 80, 30)) +
        list(np.random.normal(650, 90, 30)) +
        list(np.random.normal(450, 100, 40))
    ),
    '存活率_%': (
        list(np.clip(np.random.normal(98, 2, 30), 0, 100)) +
        list(np.clip(np.random.normal(88, 5, 30), 0, 100)) +
        list(np.clip(np.random.normal(72, 8, 40), 0, 100))
    ),
    '荧光强度': (
        list(np.random.normal(100, 10, 30)) +
        list(np.random.normal(130, 15, 30)) +
        list(np.random.normal(175, 20, 40))
    ),
    '孵化时间_h': (
        list(np.random.normal(48, 2, 30)) +
        list(np.random.normal(52, 3, 30)) +
        list(np.random.normal(58, 4, 40))
    ),
    '畸形率_%': (
        list(np.clip(np.random.normal(3, 1, 30), 0, 100)) +
        list(np.clip(np.random.normal(10, 3, 30), 0, 100)) +
        list(np.clip(np.random.normal(22, 5, 40), 0, 100))
    ),
}

df = pd.DataFrame(data)
df['游动距离_mm'] = df['游动距离_mm'].round(1)
df['存活率_%'] = df['存活率_%'].round(1)
df['荧光强度'] = df['荧光强度'].round(1)
df['孵化时间_h'] = df['孵化时间_h'].round(1)
df['畸形率_%'] = df['畸形率_%'].round(1)

# 保存CSV
df.to_csv('/home/claude/zebrafish_data.csv', index=False, encoding='utf-8-sig')
print("数据生成完成！")
print(df.head())
print(f"\n总行数: {len(df)}")
print(f"\n各组样本数:\n{df['实验组别'].value_counts()}")

# ===== 可视化 =====
colors = {'对照组': '#4CAF50', '低剂量组': '#FF9800', '高剂量组': '#F44336'}
group_order = ['对照组', '低剂量组', '高剂量组']

fig = plt.figure(figsize=(16, 12), facecolor='#F8F9FA')
fig.suptitle('Zebrafish Experiment - Data Analysis Dashboard', 
             fontsize=18, fontweight='bold', y=0.98, color='#2C3E50')

gs = gridspec.GridSpec(2, 3, figure=fig, hspace=0.4, wspace=0.35)

metrics = [
    ('心率_次/分', 'Heart Rate (bpm)', '次/分'),
    ('游动距离_mm', 'Swimming Distance (mm)', 'mm'),
    ('存活率_%', 'Survival Rate (%)', '%'),
    ('荧光强度', 'Fluorescence Intensity', 'AU'),
    ('孵化时间_h', 'Hatching Time (h)', 'h'),
    ('畸形率_%', 'Deformity Rate (%)', '%'),
]

for idx, (col, title, unit) in enumerate(metrics):
    ax = fig.add_subplot(gs[idx // 3, idx % 3])
    
    positions = [1, 2, 3]
    bp_data = [df[df['实验组别'] == g][col].values for g in group_order]
    color_list = [colors[g] for g in group_order]
    
    bp = ax.boxplot(bp_data, positions=positions, patch_artist=True,
                    widths=0.5, showfliers=True,
                    medianprops=dict(color='white', linewidth=2.5),
                    whiskerprops=dict(linewidth=1.5),
                    capprops=dict(linewidth=1.5))
    
    for patch, color in zip(bp['boxes'], color_list):
        patch.set_facecolor(color)
        patch.set_alpha(0.8)
    
    # 叠加散点
    for i, (g, pos) in enumerate(zip(group_order, positions)):
        y = df[df['实验组别'] == g][col].values
        x = np.random.normal(pos, 0.07, len(y))
        ax.scatter(x, y, alpha=0.4, s=20, color=color_list[i], zorder=5)
    
    ax.set_title(title, fontsize=11, fontweight='bold', color='#2C3E50', pad=8)
    ax.set_ylabel(unit, fontsize=9, color='#555')
    ax.set_xticks(positions)
    ax.set_xticklabels(['Control', 'Low Dose', 'High Dose'], fontsize=8.5)
    ax.set_facecolor('#FFFFFF')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.grid(axis='y', alpha=0.3, linestyle='--')

plt.savefig('/home/claude/zebrafish_analysis.png', dpi=150, bbox_inches='tight',
            facecolor='#F8F9FA')
print("\n图表已保存！")

# 打印统计摘要
print("\n===== 各组统计摘要 =====")
summary = df.groupby('实验组别')[['心率_次/分','游动距离_mm','存活率_%','畸形率_%']].mean().round(2)
print(summary)
