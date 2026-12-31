import pandas as pd
df=pd.read_csv("data.csv")
print(df.head()); print(df.tail()); print(df.shape); print(df.columns.tolist())
print("target charges"); print("features age sex bmi children smoker region")
