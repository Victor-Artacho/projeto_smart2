from flask import Flask, render_template, jsonify, send_file
import json, random, os

app = Flask(__name__)

# Carregar dados
with open('data/backlog.json') as f: backlog = json.load(f)
with open('data/riscos.json') as f: riscos = json.load(f)
with open('data/funcionarios.json') as f: funcionarios = json.load(f)
with open('data/veiculos.json') as f: veiculos = json.load(f)
with open('data/rotas.json') as f: rotas = json.load(f)

@app.route('/')
def index():
    return render_template('index.html', backlog=backlog, riscos=riscos, funcionarios=funcionarios, veiculos=veiculos, rotas=rotas)

@app.route('/api/iot_data')
def iot_data():
    data = {
        "temperatura": round(random.uniform(20,28),2),
        "combustivel": round(random.uniform(40,100),2),
        "ocupacao": random.randint(0,10)
    }
    return jsonify(data)

@app.route('/gerar_relatorio_status')
def gerar_relatorio_status():
    caminho = 'data/relatorio_status.txt'
    with open(caminho, 'w') as f:
        f.write("Resumo do projeto MaxLogTransportes:\n- Progresso: OK\n- Riscos: Monitorados\n- KPIs: Dentro da meta")
    return jsonify({"arquivo": caminho})

@app.route('/gerar_licoes_aprendidas')
def gerar_licoes_aprendidas():
    caminho = 'data/licoes_aprendidas.txt'
    with open(caminho, 'w') as f:
        f.write("Lições aprendidas no projeto MaxLogTransportes:\n1. Otimizar rotas\n2. Monitoramento contínuo da frota\n3. Treinamento constante da equipe")
    return jsonify({"arquivo": caminho})

@app.route('/download_relatorio_status')
def download_relatorio_status():
    return send_file('data/relatorio_status.txt', as_attachment=True)

@app.route('/download_licoes_aprendidas')
def download_licoes_aprendidas():
    return send_file('data/licoes_aprendidas.txt', as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)
