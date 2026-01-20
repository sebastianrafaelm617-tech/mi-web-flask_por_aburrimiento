from flask import Flask

# Creamos la aplicación
app = Flask(__name__)

# Definimos la ruta principal (la puerta de entrada)
@app.route('/')
def inicio():
    # El contenido que el servidor envía al navegador
    return '''
    <body style="font-family: Arial, sans-serif; text-align: center; background-color: #f0f2f5; padding-top: 50px;">
        
        <h1 style="color: #2c3e50;">¡Hi my bro!</h1>
        <p style="color: #7f8c8d;">hi, everyone, we learn this to connect logic with design.</p>

        <button onclick="alert('such a good boy or girl!!!')" 
                style="background-color: #4CAF50; color: white; padding: 15px 30px; 
                       border: none; border-radius: 25px; font-size: 16px; cursor: pointer;
                       box-shadow: 0 4px 6px rgba(0,0,0,0.1); transition: 0.3s;">
            Clic to see the message
        </button>

    </body>
    '''

# Iniciamos el servidor en modo prueba
if __name__ == '__main__':
    app.run(debug=True)