from flask import Flask, render_template, request, flash
from flask_wtf.csrf import CSRFProtect, generate_csrf
import forms


app = Flask(__name__)
app.secret_key = 'clave secreta'

csrf = CSRFProtect()
@app.route('/', methods=['GET','POST'])
def index():
    nombre = ''
    cantidadPersonas = 0
    cantidad = 0
    tarjeta = False
    costoTotal = 0
    csrf_token = generate_csrf()
    boletosValidator = forms.BoletosValidator(request.form)
    if request.method == 'POST' and boletosValidator.validate():
        
        nombre = boletosValidator.nombre.data
        cantidadPersonas = boletosValidator.cantidadPersonas.data
        cantidad = boletosValidator.cantidad.data
        tarjeta = boletosValidator.tarjeta.data
        costoTotal = calculoCostoTotal(cantidad,tarjeta)
        flash(f'Costo {costoTotal}')
        
    return render_template(
            'index.html',
            form = boletosValidator,
            nombre = nombre, 
            cantidadPersonas = cantidadPersonas,
            cantidad = cantidad,
            totalCosto = costoTotal, 
            csrf_token = csrf_token) 
    
def calculoCostoTotal (cantidad,tarjeta):
    costo = 12
    totalCosto = 0
    totalCosto = cantidad * costo
    if cantidad >= 3 and cantidad <= 5 :
        totalCosto  *= .90
    elif cantidad > 5:
        totalCosto *= .85
        
    if tarjeta:
        totalCosto *= .90    
    return totalCosto


if __name__ == '__main__':
    csrf.init_app(app)
    app.run(debug=True)