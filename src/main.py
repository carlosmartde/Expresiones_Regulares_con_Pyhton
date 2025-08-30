from flask import Flask, render_template, request, jsonify
import re

app = Flask(__name__)

def validar_nombre_apellido(texto):
    # Patrones de validación
    patron_tres_vocales_seguidas = r'[aeiouAEIOU]{3}'
    patron_tres_vocales = r'.*[aeiouAEIOU].*[aeiouAEIOU].*[aeiouAEIOU]'
    patron_dos_palabras = r'\w+\s+\w+'
    patron_frase_20_30 = r'^.{20,30}$'
    patron_dos_a_dos_e = r'.*a.*a.*e.*e|.*a.*e.*a.*e|.*a.*e.*e.*a|.*e.*a.*a.*e|.*e.*a.*e.*a|.*e.*e.*a.*a'

    if (re.search(patron_tres_vocales_seguidas, texto) or
        re.search(patron_tres_vocales, texto) or
        re.search(patron_dos_palabras, texto) or
        re.search(patron_frase_20_30, texto) or
        re.search(patron_dos_a_dos_e, texto)):
        return True
    return False

def validar_email(email):
    patron_email = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(patron_email, email) is not None

@app.route('/')
def index():
    return render_template('register.html')

@app.route('/register', methods=['POST'])
def register():
    nombre = request.form.get('nombre')
    apellido = request.form.get('apellido')
    email = request.form.get('email')
    
    errores = {}
    
    if not validar_nombre_apellido(nombre):
        errores['nombre_error'] = "El nombre no cumple con los criterios requeridos"
    
    if not validar_nombre_apellido(apellido):
        errores['apellido_error'] = "El apellido no cumple con los criterios requeridos"
    
    if not validar_email(email):
        errores['email_error'] = "El email no es válido"
    
    if errores:
        return jsonify({"success": False, "message": "Por favor, compruebe que los textos ingresados cumplan con las indicaciones sugeridas."})
    
    return jsonify({"success": True, "message": "Se ha registrado satisfactoriamente."})

if __name__ == '__main__':
    app.run(debug=True)
