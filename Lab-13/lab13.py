import pandas as pd, joblib
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score
df=pd.read_csv("train.csv")
print(df.head()); print(df.tail()); print(df.shape); print(df.columns.tolist()); print(df.dtypes); print(df.isna().sum())
print(df["Survived"].value_counts(normalize=True))
print(df.groupby("Sex")["Survived"].mean()); print(df.groupby("Pclass")["Survived"].mean())
print("duplicates",df.duplicated().sum())
X=df[["Pclass","Sex","Age","SibSp","Parch","Fare","Embarked"]]; y=df["Survived"]
Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=0.2,random_state=42,stratify=y)
num=["Pclass","Age","SibSp","Parch","Fare"]; cat=["Sex","Embarked"]
pre=ColumnTransformer([("num",Pipeline([("imp",SimpleImputer(strategy="median")),("sc",StandardScaler())]),num),("cat",Pipeline([("imp",SimpleImputer(strategy="most_frequent")),("oh",OneHotEncoder(handle_unknown="ignore"))]),cat)])
models={"Logistic Regression":LogisticRegression(max_iter=1000),"Decision Tree":DecisionTreeClassifier(random_state=42),"Random Forest":RandomForestClassifier(random_state=42),"SVM":SVC()}
best=None; ba=0
for n,m in models.items():
 p=Pipeline([("pre",pre),("model",m)]); p.fit(Xtr,ytr); a=accuracy_score(yte,p.predict(Xte)); print(n,round(a,4))
 if a>ba: ba=a; best=p; bn=n
print("Best",bn,ba)
joblib.dump(best,"model.pkl")
