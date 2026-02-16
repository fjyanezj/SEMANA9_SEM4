from flask import Flask

app = Flask(__name__)

# 1. Ruta Principal (Home)
@app.route('/')
def home():
    return "<h1>Bienvenido al Sistema de Citas Médicas - Clínica SaludVital</h1><p>Gestione sus consultas de forma rápida y segura.</p>"

# 2. Ruta Dinámica (Adaptada al negocio)
@app.route('/cita/<paciente>')
def agendar_cita(paciente):
    # Aquí simulamos una respuesta coherente con el negocio
    return f"<h2>Hola, {paciente}</h2><p>Tu solicitud de cita médica está en proceso. Te notificaremos pronto.</p>"

if __name__ == '__main__':
    app.run(debug=True)