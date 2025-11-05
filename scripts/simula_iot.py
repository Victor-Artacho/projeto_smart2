import csv, random
from datetime import datetime
with open('data/iot_data.csv','a',newline='') as f:
 writer=csv.writer(f)
 hora=datetime.now().strftime('%H:%M:%S')
 temp=round(random.uniform(20,28),2)
 energia=round(random.uniform(100,500),2)
 ocup=random.randint(0,10)
 writer.writerow([hora,temp,energia,ocup])
 print('Dados IoT simulados adicionados!')