import pandas as pd

df = pd.read_csv("zebrafish_data.csv")

print(df.groupby("实验组别").mean(numeric_only=True))
