def area_quadrado():
    lado = float(input("Digite o valor do lado do quadrado: "))
    area_total = lado**2
    print(f"Área total: {area_total:.2f}")

def area_circulo():
    pi = 3.14
    raio = float(input("Digite o valor do raio do circulo: "))
    area_total = pi*(raio**2)
    print(f"Área total: {area_total:.2f}")

def area_retangulo():
    base = float(input("Defina o valor da base: "))
    altura = float(input("Defina o valor da altura: "))
    area_total = base*altura
    print(f"Área total: {area_total:.2f}")

def area_triangulo():
    base = float(input("Defina o valor da base: "))
    altura = float(input("Defina o valor da altura: "))
    area_total = (base*altura)/2
    print(f"Área total: {area_total:.2f}")

def calcular():   
    
    while True:

        operacao: str = input("Escolha a forma Geométrica: \nq - quadrado \nt - triângulo \nc - circulo\nr - retângulo \ns para Sair ")
        
        
        match operacao:
            case "q":
                area_quadrado()
            case "c":
                area_circulo()
            case "t":
                area_triangulo()
            case "r":
                area_retangulo()
            case "s":
                break  
            case _:
                print("Operação inválida!")
        
    print("Cálculo finalizado.")


calcular()