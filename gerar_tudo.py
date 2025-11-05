import os
import json
import random
from datetime import datetime

# Criar subpastas
pastas = ['templates', 'static/css', 'static/js', 'data', 'scripts']
for pasta in pastas:
    os.makedirs(pasta, exist_ok=True)

# Dados simulados
backlog = [
    {"nome": "Digitalização de rotas", "status": "Em andamento"},
    {"nome": "Implementação de sensores IoT na frota", "status": "Não iniciado"},
    {"nome": "Treinamento da equipe", "status": "Não iniciado"}
]

riscos = [
    {"nome": "Atraso de entrega", "probabilidade": "Alta"},
    {"nome": "Falha de veículo", "probabilidade": "Média"}
]

funcionarios = [
    {"nome": "Carlos Silva", "cargo": "Motorista", "status": "Ativo"},
    {"nome": "Ana Souza", "cargo": "Despachante", "status": "Ativo"},
    {"nome": "Pedro Lima", "cargo": "Gerente de Frota", "status": "Inativo"}
]

veiculos = [
    {"placa": "ABC-1234", "status": "Em rota", "km": 12000, "combustivel": "70%"},
    {"placa": "DEF-5678", "status": "Disponível", "km": 8000, "combustivel": "100%"},
    {"placa": "GHI-9012", "status": "Manutenção", "km": 20000, "combustivel": "50%"}
]

rotas = [
    {"rota": "Rota A", "entregas": 5, "entregas_no_prazo": 4},
    {"rota": "Rota B", "entregas": 3, "entregas_no_prazo": 3},
    {"rota": "Rota C", "entregas": 6, "entregas_no_prazo": 5}
]

# Criar arquivos JSON
arquivos_dados = {
    'data/backlog.json': backlog,
    'data/riscos.json': riscos,
    'data/funcionarios.json': funcionarios,
    'data/veiculos.json': veiculos,
    'data/rotas.json': rotas
}

for caminho, conteudo in arquivos_dados.items():
    with open(caminho, 'w', encoding='utf-8') as f:
        json.dump(conteudo, f, indent=2)

# Arquivos do projeto
arquivos = {
    'app.py': """from flask import Flask, render_template, jsonify, send_file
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
        f.write("Resumo do projeto MaxLogTransportes:\\n- Progresso: OK\\n- Riscos: Monitorados\\n- KPIs: Dentro da meta")
    return jsonify({"arquivo": caminho})

@app.route('/gerar_licoes_aprendidas')
def gerar_licoes_aprendidas():
    caminho = 'data/licoes_aprendidas.txt'
    with open(caminho, 'w') as f:
        f.write("Lições aprendidas no projeto MaxLogTransportes:\\n1. Otimizar rotas\\n2. Monitoramento contínuo da frota\\n3. Treinamento constante da equipe")
    return jsonify({"arquivo": caminho})

@app.route('/download_relatorio_status')
def download_relatorio_status():
    return send_file('data/relatorio_status.txt', as_attachment=True)

@app.route('/download_licoes_aprendidas')
def download_licoes_aprendidas():
    return send_file('data/licoes_aprendidas.txt', as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)
""",

    'requirements.txt': "flask\n",

    'templates/index.html': """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<title>MaxLogTransportes Dashboard</title>
<link rel="stylesheet" href="{{ url_for('static', filename='css/style.css') }}">
<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
<script src="https://kit.fontawesome.com/a076d05399.js" crossorigin="anonymous"></script>
</head>
<body>
<nav class="navbar">
    <h2>MaxLogTransportes</h2>
    <ul>
        <li onclick="showModule('modulo1')">Projetos</li>
        <li onclick="showModule('modulo2')">IoT</li>
        <li onclick="showModule('modulo3')">Análise</li>
        <li onclick="showModule('modulo4')">Relatórios</li>
    </ul>
</nav>

<div class="content">
    <div id="modulo1" class="module active">
        <h1>Dashboard de Gerenciamento de Projetos</h1>
        <div class="cards">
            <div class="card"><h3>Backlog</h3><ul>{% for item in backlog %}<li>{{ item.nome }} - {{ item.status }}</li>{% endfor %}</ul></div>
            <div class="card"><h3>Riscos</h3><ul>{% for r in riscos %}<li>{{ r.nome }} - {{ r.probabilidade }}</li>{% endfor %}</ul></div>
            <div class="card"><h3>KPIs</h3><ul><li>Velocity: 75%</li><li>CPI: 1.05</li><li>SPI: 0.95</li></ul></div>
        </div>
    </div>

    <div id="modulo2" class="module">
        <h1>Dashboard IoT</h1>
        <canvas id="chartTemp"></canvas>
        <canvas id="chartComb"></canvas>
    </div>

    <div id="modulo3" class="module">
        <h1>Análise e Insights</h1>
        <canvas id="graficoRotas"></canvas>
    </div>

    <div id="modulo4" class="module">
        <h1>Relatórios Inteligentes</h1>
        <button class="btn" onclick="gerarRelatorio()"><i class="fas fa-file-alt"></i> Gerar Relatório de Status</button>
        <button class="btn" onclick="gerarLicoes()"><i class="fas fa-lightbulb"></i> Gerar Lições Aprendidas</button>
    </div>
</div>

<script>
function showModule(id){
    document.querySelectorAll('.module').forEach(m=>m.classList.remove('active'));
    document.getElementById(id).classList.add('active');
}

// Gráficos IoT
let ctxTemp = document.getElementById('chartTemp').getContext('2d');
let chartTemp = new Chart(ctxTemp, {type:'line', data:{labels:[], datasets:[{label:'Temperatura (°C)', data:[], borderColor:'red', fill:false}]}, options:{scales:{y:{beginAtZero:true}}}});
let ctxComb = document.getElementById('chartComb').getContext('2d');
let chartComb = new Chart(ctxComb, {type:'line', data:{labels:[], datasets:[{label:'Combustível (%)', data:[], borderColor:'green', fill:false}]}, options:{scales:{y:{beginAtZero:true}}}});

function atualizarIoT(){
    fetch('/api/iot_data').then(r=>r.json()).then(data=>{
        let hora = new Date().toLocaleTimeString();
        chartTemp.data.labels.push(hora);
        chartTemp.data.datasets[0].data.push(data.temperatura);
        chartComb.data.labels.push(hora);
        chartComb.data.datasets[0].data.push(data.combustivel);
        if(chartTemp.data.labels.length>20){chartTemp.data.labels.shift(); chartTemp.data.datasets[0].data.shift(); chartComb.data.labels.shift(); chartComb.data.datasets[0].data.shift();}
        chartTemp.update(); chartComb.update();
    });
}
setInterval(atualizarIoT,5000);

// Gráfico de Rotas
let rotas = {{ rotas|tojson }};
let ctxRotas = document.getElementById('graficoRotas').getContext('2d');
new Chart(ctxRotas, {type:'bar', data:{labels:rotas.map(r=>r.rota), datasets:[{label:'Entregas no Prazo', data:rotas.map(r=>r.entregas_no_prazo), backgroundColor:'blue'}]}, options:{responsive:true}});

// Relatórios Inteligentes com animação
function gerarRelatorio(){
    let btn = event.target;
    btn.classList.add('success');
    setTimeout(()=>btn.classList.remove('success'),800);
    fetch('/gerar_relatorio_status').then(r=>r.json()).then(d=>{
        alert('Relatório de Status gerado! Clique em OK para baixar.');
        window.location.href='/download_relatorio_status';
    });
}

function gerarLicoes(){
    let btn = event.target;
    btn.classList.add('success');
    setTimeout(()=>btn.classList.remove('success'),800);
    fetch('/gerar_licoes_aprendidas').then(r=>r.json()).then(d=>{
        alert('Lições Aprendidas geradas! Clique em OK para baixar.');
        window.location.href='/download_licoes_aprendidas';
    });
}
</script>
</body>
</html>""",

    'static/css/style.css': """body{margin:0;font-family:Arial,sans-serif;background:#f4f6f8;}
.navbar{position:fixed;top:0;width:100%;height:60px;background:#34495e;color:#fff;display:flex;align-items:center;padding:0 20px;z-index:1000;box-shadow:0 2px 5px rgba(0,0,0,0.3);}
.navbar h2{margin:0;color:#fff;}
.navbar ul{list-style:none;display:flex;margin:0;padding:0;flex:1;justify-content:center;}
.navbar ul li{margin:0 20px;cursor:pointer;transition:0.3s;}
.navbar ul li:hover{color:#f39c12;}
.content{margin-top:70px;padding:20px;}
.cards{display:flex;gap:20px;flex-wrap:wrap;}
.card{background:#fff;padding:15px;border-radius:8px;flex:1;min-width:200px;box-shadow:0 2px 6px rgba(0,0,0,0.15);transition:0.3s;}
.card:hover{transform:translateY(-5px);box-shadow:0 5px 15px rgba(0,0,0,0.3);}
.module{display:none;}
.module.active{display:block;}
canvas{width:100%;max-width:800px;margin-top:20px;}
.btn{background:#3498db;color:#fff;border:none;padding:10px 15px;margin:5px;border-radius:5px;cursor:pointer;transition:0.3s;display:inline-flex;align-items:center;}
.btn i{margin-right:8px;}
.btn:hover{background:#2980b9;}
.btn.success{background:#2ecc71;}"""
}

# Criar arquivos restantes
for caminho, conteudo in arquivos.items():
    with open(caminho, 'w', encoding='utf-8') as f:
        f.write(conteudo)

print("Projeto MaxLogTransportes atualizado com dashboard visual, animações e relatórios interativos!")
