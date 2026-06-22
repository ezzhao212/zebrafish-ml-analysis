import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

# 1. 读取数据
df = pd.read_csv("zebrafish_data.csv")

# 2. 准备特征和标签
X = df[["心率_次/分", "游动距离_mm", "存活率_%", "荧光强度", "孵化时间_h", "畸形率_%"]]
y = df["实验组别"]

# 3. 拆分训练集和测试集（80%训练，20%测试）
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. 训练模型
model = RandomForestClassifier()
model.fit(X_train, y_train)

# 5. 预测 + 评估
y_pred = model.predict(X_test)
print("准确率：", accuracy_score(y_test, y_pred))
print("\n详细报告：")
print(classification_report(y_test, y_pred))

# 6. 预测一条新样本
new_sample = pd.DataFrame([{
    "心率_次/分": 120,
    "游动距离_mm": 500,
    "存活率_%": 75,
    "荧光强度": 160,
    "孵化时间_h": 55,
    "畸形率_%": 18
}])
result = model.predict(new_sample)
print("\n新样本预测结果：", result[0])