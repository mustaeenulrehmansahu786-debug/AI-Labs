from flask import Flask,request
import joblib,pandas as pd
app=Flask(__name__); model=joblib.load("model.pkl")
@app.route("/",methods=["GET","POST"])
def home():
 r=""
 if request.method=="POST":
  try:
   d={k:[request.form[k]] for k in ["Pclass","Sex","Age","SibSp","Parch","Fare","Embarked"]}
   for k in ["Pclass","Age","SibSp","Parch","Fare"]: d[k]=[float(d[k][0])]
   r="Survived" if model.predict(pd.DataFrame(d))[0]==1 else "Did not survive"
  except: r="Invalid input"
 return f"""<h2>Titanic Survival</h2><form method=post>
 Pclass <input name=Pclass><br>Sex <input name=Sex><br>Age <input name=Age><br>SibSp <input name=SibSp><br>Parch <input name=Parch><br>Fare <input name=Fare><br>Embarked <input name=Embarked><br><button>Predict</button></form><h3>{r}</h3>"""
if __name__=="__main__": app.run(debug=True)
