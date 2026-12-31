import pandas as pd
df=pd.read_csv("Titanic-Dataset.csv")
print(df.shape); print(df.isna().sum())
df["Age"]=df["Age"].fillna(df["Age"].median())
df.to_csv("Titanic-Cleaned.csv",index=False)
print("cleaned saved")
