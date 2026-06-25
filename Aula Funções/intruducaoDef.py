def calculo_par(x):
    if x % 2 == 0:
        print("PAR")
    else:
        print("ÍMPAR")

while True:
    
    valor = int(input("Digite o valor a ser verificado: "))
    calculo_par(valor)
    
    continuar = input("Verificar outro? (s/n): ").lower()
    if continuar != 's':
        break

