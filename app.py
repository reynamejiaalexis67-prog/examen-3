from flask import Flask, render_template,request

app = Flask(__name__)


        
@app.route('/hijs')
def hellojs():
    
  return render_template('hellojs.html')
    
@app.route('/')
def index():
    
  return render_template('index.html')
    
@app.route('/comparar')
def comparar():
    
  return render_template('comparar.html')
    
    
    

if __name__ == "__main__":
    app.run(debug=True)

    

    
    