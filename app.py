from flask import Flask, render_template,request
from entidades.numero import Azar

app = Flask(__name__)



#creamos nuestra ruta principal
@app.route('/')
def index():
    #creamos nuestro numero al azar 
    return render_template('index.html', method=['POST'])
    try:
        num2 = int(requeste.form.get('value3'))
        
        dado = Azar(num2)
        respuesta = dado
        
        return render_template('adivina.html',respuesta=respuesta)
        
    except(ValueError):
        return render_template('adivina.html',respuesta=None)
        

















if __name__ == "__main__":
    app.run(debug=True)

    

    
    