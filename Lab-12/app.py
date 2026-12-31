from flask import Flask,request
import joblib
app=Flask(__name__); model=joblib.load('model.pkl')
@app.route('/',methods=['GET','POST'])
def home():
 r=''
 if request.method=='POST':
  try:
   x=[float(request.form[k]) for k in ['sepal_length','sepal_width','petal_length','petal_width']]
   r='Prediction: '+str(model.predict([x])[0])
  except: r='Error: please enter valid numbers'
 return f'<h2>Iris Prediction</h2><form method=post>'+''.join(f"{k} <input name={k}><br>" for k in ['sepal_length','sepal_width','petal_length','petal_width'])+f'<button>Predict</button></form><p>{r}</p>'
if __name__=='__main__': app.run(debug=True)
