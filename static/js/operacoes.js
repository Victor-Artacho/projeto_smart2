let rotas={{ rotas|tojson }};
let ctx=document.getElementById('graficoRotas').getContext('2d');
let entregas=rotas.map(r=>r.entregas_no_prazo);
let nomes=rotas.map(r=>r.rota);
new Chart(ctx,{type:'bar',data:{labels:nomes,datasets:[{label:'Entregas no Prazo',data:entregas,backgroundColor:'blue'}]}});