def gerar_relatorio():
 relatorio='Resumo do projeto Smart Office:\n- Progresso: OK\n- Riscos: Monitorados\n- KPIs: Dentro da meta'
 with open('data/relatorio.txt','w') as f:
  f.write(relatorio)
 print('Relatório gerado!')

if __name__=='__main__':
 gerar_relatorio()