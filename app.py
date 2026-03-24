from flask import Flask
from flask_restx import Api, Resource, fields # [cite: 39, 81]

app = Flask(__name__) # [cite: 44, 82]

# Configuración de la interfaz Swagger en el navegador
api = Api(app, 
    version='1.0', 
    title='APIs de Cálculo de Pau',
    description='Interfaz interactiva para calcular promedios y convertir temperaturas',
    doc='/' # Esto hace que la interfaz cargue en la página principal [cite: 51, 106]
)

# Modelos para que la interfaz sepa qué pedirte
modelo_promedio = api.model('Promedio', {
    'nombre': fields.String(required=True, description='Nombre del estudiante'),
    'calificaciones': fields.List(fields.Float, required=True, description='Lista de notas (ej. [8, 9, 10])')
})

modelo_temperatura = api.model('Temperatura', {
    'valor': fields.Float(required=True, description='Valor de la temperatura'),
    'escala': fields.String(required=True, description='Escala de origen: C o F')
})

# --- EJERCICIO 1: PROMEDIO ---
@api.route('/promedio') # [cite: 48, 83]
class Promedio(Resource):
    @api.expect(modelo_promedio)
    def post(self): # [cite: 52]
        """Calcula el promedio de una lista de notas"""
        datos = api.payload # [cite: 55, 84]
        nombre = datos['nombre'] # [cite: 58, 85]
        notas = datos['calificaciones'] # [cite: 59, 86]
        
        # Suma las notas y divide entre la cantidad [cite: 65, 68, 69, 70, 87]
        promedio = sum(notas) / len(notas)
        
        return {
            "estudiante": nombre,
            "promedio": round(promedio, 2)
        }, 200 # [cite: 73, 78, 88, 89, 90]

# --- EJERCICIO 2: TEMPERATURA ---
@api.route('/convertir-temperatura')
class Temperatura(Resource):
    @api.expect(modelo_temperatura)
    def post(self):
        """Convierte temperatura entre Celsius y Fahrenheit"""
        datos = api.payload
        valor = datos['valor']
        escala = datos['escala'].upper()
        
        if escala == 'C':
            # Fórmula de Celsius a Fahrenheit
            res = (valor * 9/5) + 32
            unidad = "Fahrenheit"
        elif escala == 'F':
            # Fórmula de Fahrenheit a Celsius
            res = (valor - 32) * 5/9
            unidad = "Celsius"
        else:
            api.abort(400, "Escala no válida. Usa C o F")
            
        return {
            "valor_original": valor,
            "escala_origen": escala,
            "resultado": round(res, 2),
            "unidad_destino": unidad
        }, 200

if __name__ == '__main__': # [cite: 91, 92]
    app.run(debug=True) # [cite: 93]