function atualizarFrota(){
fetch('/api/atualizar_veiculos')
.then(res=>res.json())
.then(data=>{
let tabela=document.getElementById('veiculos-table');
tabela.innerHTML='<tr><th>Placa</th><th>Status</th><th>KM</th><th>Combustível</th></tr>';
data.forEach(v=>{
tabela.innerHTML+='<tr><td>'+v.placa+'</td><td>'+v.status+'</td><td>'+v.km+'</td><td>'+v.combustivel+'</td></tr>';
});
let statusCount={'Em rota':0,'Disponível':0,'Manutenção':0};
data.forEach(v=>statusCount[v.status]++);
let ctx=document.getElementById('graficoVeiculos').getContext('2d');
new Chart(ctx,{type:'doughnut',data:{labels:Object.keys(statusCount),datasets:[{label:'Veículos',data:Object.values(statusCount),backgroundColor:['red','green','orange']}]}});});}