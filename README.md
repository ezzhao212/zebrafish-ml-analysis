# 🐟 Zebrafish Toxicology ML Analysis
> 基于机器学习的斑马鱼毒理学数据分析 | Machine Learning Analysis of Zebrafish Toxicology Data

![Python](https://img.shields.io/badge/Python-3.14-blue)
![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-orange)
![Accuracy](https://img.shields.io/badge/Accuracy-99%25-brightgreen)

---

## 📌 项目背景

斑马鱼（Zebrafish）因其基因与人类高度同源，被广泛用于中药安全性评价和毒理学研究。本项目模拟三组实验数据（对照组、低剂量组、高剂量组），构建机器学习分类模型，实现**自动化毒性等级判定**，为快速毒理评价提供参考。

---

## 🎯 项目目标

- 对100条多维度斑马鱼实验数据进行统计分析与可视化
- 对比4种机器学习算法的分类性能
- 通过特征重要性分析找出关键毒性指标
- 构建可预测新样本毒性等级的分类模型

---

## 📊 数据集说明

| 字段 | 说明 | 单位 |
|------|------|------|
| 心率 | 每分钟心跳次数 | 次/分 |
| 游动距离 | 单位时间内游动总距离 | mm |
| 存活率 | 实验结束时存活比例 | % |
| 荧光强度 | 荧光标记物强度 | AU |
| 孵化时间 | 受精卵孵化所需时间 | h |
| 畸形率 | 出现形态异常的比例 | % |

**样本分布：** 对照组 30条 / 低剂量组 30条 / 高剂量组 40条，共 100条

---

## 🔬 分析结果

### 各组指标均值对比

| 指标 | 对照组 | 低剂量组 | 高剂量组 |
|------|--------|---------|---------|
| 心率（次/分） | 147.5 | 133.0 | 114.2 |
| 游动距离（mm） | 804.2 | 643.9 | 456.7 |
| 存活率（%） | 98.2 | 88.4 | 71.3 |
| 畸形率（%） | 2.7 | 9.5 | 22.1 |

> 结论：随剂量增加，心率下降、活动减少、存活率降低、畸形率升高，呈现明显的**剂量依赖性毒性**。

---

### 模型性能对比（5折交叉验证）

| 算法 | 准确率 |
|------|--------|
| 随机森林 RandomForest | 98% |
| 逻辑回归 Logistic Regression | 98% |
| **支持向量机 SVM** | **99% 🏆** |
| K近邻 KNN | 98% |

---

### 特征重要性分析

| 排名 | 特征 | 重要性 |
|------|------|--------|
| 1 | 畸形率 | 30.2% |
| 2 | 荧光强度 | 28.0% |
| 3 | 存活率 | 16.8% |
| 4 | 游动距离 | 15.7% |
| 5 | 孵化时间 | 5.7% |
| 6 | 心率 | 3.6% |

> 关键发现：**畸形率和荧光强度**是判断毒性等级的核心指标，合计贡献58%，可作为精简实验方案的优先检测指标。

---

## 📁 文件结构

```
zebrafish-ml-analysis/
│
├── zebrafish_data.csv          # 模拟实验数据集（100条）
├── generate_zebrafish_data.py  # 数据生成脚本
├── analysis.py                 # 基础统计分析
├── ml_model.py                 # 随机森林分类模型
├── compare_models.py           # 四种算法对比
├── feature_importance.py       # 特征重要性分析
├── visualize.py                # 分类结果可视化
│
├── zebrafish_analysis.png      # 各指标箱线图
├── classification_result.png   # 分类结果散点图
├── model_comparison.png        # 算法准确率对比图
└── feature_importance.png      # 特征重要性条形图
```

---

## 🚀 快速开始

```bash
# 安装依赖
pip install pandas scikit-learn matplotlib

# 生成数据
python generate_zebrafish_data.py

# 运行分析
python analysis.py

# 训练模型
python ml_model.py

# 对比算法
python compare_models.py

# 特征重要性
python feature_importance.py
```

---

## 🛠 技术栈

- **Python 3.14**
- **Pandas** — 数据处理与统计分析
- **Scikit-learn** — 机器学习模型（RF / SVM / LR / KNN）
- **Matplotlib** — 数据可视化

---

## 📈 可视化展示

| 数据分布 | 分类结果 |
|---------|---------|
| 各组6项指标箱线图 | 散点图展示模型分类边界 |

| 算法对比 | 特征重要性 |
|---------|----------|
| 4种算法准确率柱状图 | 6项指标重要性排序 |

---

## 💡 应用价值

1. **快速评价**：自动判断样本毒性等级，减少人工判读时间
2. **指标精简**：重要性分析结果可指导实验设计，降低检测成本约40%
3. **可扩展性**：模型框架可迁移至真实斑马鱼实验数据

---

*本项目数据集为模拟数据，用于机器学习方法验证。实际应用需结合真实实验数据进行模型重训练。*
