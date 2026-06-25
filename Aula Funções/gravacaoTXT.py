def gravarTexto(f_nome,f_telefone,f_email):

    with open("contatos.txt", "a") as arquivo:

        arquivo.write(f"{f_nome} - {f_telefone} - {f_email}")
        print("Dados gravados!")

def lerTexto():

    with open("contatos.txt", "r") as arquivo:

        dados = arquivo.readlines
        return dados


def main():

    while True:
        opcao = input("Selecione uma ação:\n1 - Salvar Contato\n2 - Exibir Contato\n0 - Encerrar\n")

        match opcao:

            case "1":
                nome: str = input("Informe o nome:\n")
                telefone: str = input("Informe o telefone:\n")
                email: str = input("Informe o email:\n")

                gravarTexto(nome, telefone, email)
            
            case "2":
                contato = int(input("Informe o número do contato que deseja ver:\n"))
                dados = lerTexto()
                for contato in dados:
                    print(dados[contato])
            
            case "0":
                print("Encerrado")
                break

main()