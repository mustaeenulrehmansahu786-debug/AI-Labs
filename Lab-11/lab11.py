import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
df=pd.read_csv("train.csv")
X=pd.get_dummies(df[["Pclass","Sex","Age","SibSp","Parch","Fare","Embarked"]].fillna(df.median(numeric_only=True)),columns=["Sex","Embarked"])
y=df["Survived"]
Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=0.2,random_state=42)
m=LogisticRegression(max_iter=1000).fit(Xtr,ytr)
print(accuracy_score(yte,m.predict(Xte)))
