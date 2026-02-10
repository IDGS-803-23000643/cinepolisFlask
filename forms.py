from wtforms import Form, validators, IntegerField, StringField, BooleanField, ValidationError

class BoletosValidator(Form):
    nombre = StringField("Nombre",[validators.DataRequired(message='datos necesarios'), validators.length(min=3,max=20,message='No te pases de listo')])
    cantidadPersonas = IntegerField("Cantidad de Personas",[ validators.DataRequired(message='campo necesario'), validators.NumberRange(min=1, max=20, message='No pueden comprar mas de 20 y menos de 1')])
    cantidad = IntegerField("Cantidad",[ validators.DataRequired(message='campo necesario')])
    tarjeta =  BooleanField("Tarjeta")
    
    #Para poder validar la cantidad de boletos tuve que hacer una validacion
    #personalizada por que no se puede calcular el maximo en el mismo campo
    #este toma todos los campos seleciona el necesario, se calcula y hace la validacion
    def validate_cantidad (self, field):
        max = self.cantidadPersonas.data * 7
        if field.data > max:
            # raise solo sirve para mandar mensajes de error 
            raise ValidationError(f'No puedes comprar mas de {max} boletos')
        elif field.data < 0:
            raise ValidationError(f'No puedes comprar menos de 1 boleto')