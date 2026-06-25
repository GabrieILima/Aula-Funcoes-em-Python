'''
Projeto 02 - Sistema de Votação Eletrônica.
Crie um sistema de votação para 3 candidatos, além de votos nulos.
Quando o usuário digitar 0 o sistema para o loop e exibe o total de votos
para cada candidato, além de quem ganhou.
'''

print("Urna dos EUA")

candidato1 = int(input("Defina o número do candidato 1: "))
candidato2 = int(input("Defina o número do candidato 2: "))
candidato3 = int(input("Defina o número do candidato 3: "))

votosCand1 = 0
votosCand2 = 0
votosCand3 = 0
votosNulos = 0  

def votacao():
    global votosCand1
    global votosCand2
    global votosCand3
    global votosNulos 


    while True:
        votado = int(input(f"\nEscolha seu candidato:\n{candidato1} - Fulano\n{candidato2} - DeTal\n{candidato3} - Ciclano\n0 - Encerrar\n"))

        match votado:
            case 0:
                print("Votação Encerrada")
                break

            case _ if votado == candidato1:
                confirma = input(f"Você selecionou {candidato1} - Fulano. Você confirma? S/N\n").upper()
                if confirma == "S":
                    votosCand1 += 1
                    print("Trulululu")

            case _ if votado == candidato2:
                confirma = input(f"Você selecionou {candidato2} - DeTal. Você confirma? S/N\n").upper()   
                if confirma == "S":
                    votosCand2 += 1
                    print("Trulululu")

            case _ if votado == candidato3:
                confirma = input(f"Você selecionou {candidato3} - Ciclano. Você confirma? S/N\n").upper()  
                if confirma == "S":
                    votosCand3 += 1
                    print("Trulululu")
            
            case _:
                confirma = input(f"Você digitou um número inválido. Confirmar voto NULO? S/N\n").upper()
                if confirma == "S":
                    votosNulos += 1
                    print("Trulululu")


def verificaResultado():
    global votosCand1
    global votosCand2
    global votosCand3
    global votosNulos

    print("\n=== RESULTADO ===")
    print(f"Fulano: {votosCand1} | DeTal: {votosCand2} | Ciclano: {votosCand3} | Nulos: {votosNulos}")
    
    maior = max(votosCand1, votosCand2, votosCand3)
    if maior == 0:
        print("Nenhum voto válido.")
    elif votosCand1 == maior and votosCand1 != votosCand2 and votosCand1 != votosCand3:
        print("Vencedor: Fulano")
    elif votosCand2 == maior and votosCand2 != votosCand1 and votosCand2 != votosCand3:
        print("Vencedor: DeTal")
    elif votosCand3 == maior and votosCand3 != votosCand1 and votosCand2 != votosCand3:
        print("Vencedor: Ciclano")
    else:
        print("Houve um empate!")

votacao()
verificaResultado()
