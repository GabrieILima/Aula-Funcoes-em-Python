'''
Projeto 01 - Crie um simulador de corridas de Uber. - Baseado na distancia em KM e
no horário(considere 24 horas como 13, 14, 19 20 etc). Calcule o valor pago por corrida.
Se for horário de pico entre 17 e 19 o valor tem uma taxa extra de R$2.50 por KM.
(valor base R$3.00 por km)
'''

from datetime import datetime

print("Uber da shopee")

partida: str = input("Digite o local de partida: \n")
chegada: str = input("Digite o local de chegada: \n")

km: float = float(input("Digite a kilimetragem total: "))

def tarifa():
    
    global km

    hora: int = datetime.now().hour
    print(hora)

    if hora >= 17 and hora <=19:
        total_corrida = km * 5.5
        print(f"R${total_corrida:.2f}")
    else:
        total_corrida = km*3
        print(f"R${total_corrida:.2f}")
tarifa()