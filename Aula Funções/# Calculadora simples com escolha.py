def somar():

    num1: int = int(input("\nDigite o primeiro numero: "))
    num2: int = int(input("Digite o segundo numero: "))
       
    resultado = num1 + num2

    print(f'A soma de {num1} e {num2} é {resultado}')

def subt():
    num1: int = int(input("\nDigite o primeiro numero: "))
    num2: int = int(input("Digite o segundo numero: "))
       
    resultado = num1 - num2

    print(f'A subtração de {num1} e {num2} é {resultado}')

def multi():
    num1: int = int(input("\nDigite o primeiro numero: "))
    num2: int = int(input("Digite o segundo numero: "))
       
    resultado = num1 * num2

    print(f'A multiplicação de {num1} e {num2} é {resultado}')

def dividir():
    num1: int = int(input("\nDigite o primeiro numero: "))
    num2: int = int(input("Digite o segundo numero: "))
       
    resultado = num1 / num2

    print(f'A divisão de {num1} e {num2} é {resultado}')

def expo():
    
    num1: int = int(input("\nDigite o primeiro numero: "))
    num2: int = int(input("Digite o segundo numero: "))
       
    resultado = num1 ** num2

    print(f'{num1} elevado à {num2} é {resultado}')


def calcular():   
    
    while True:

        operacao: str = input("Digite o tipo de operação ( + ; - ; * ; /;**; s para Sair ): ")
        
        
        match operacao:
            case "+":
                somar()
                
            case "-":
                subt()
            case "/":
                dividir()
            case "*":
                multi()
            case "**":
                expo()
            case "s":
                break  
            case _:
                print("Operação inválida!")
        
    print("Cálculo finalizado.")


calcular()
