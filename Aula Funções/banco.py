saldo: float = 0.0
senha: str = "123456"
usuario: str = "12345678901"
acesso_liberado = False

def alterarSenha():
    global senha
    global acesso_liberado

    password: str = input("Digite a senha atual:\n")

    if password == senha:
        novaSenha:str = input("Digite a nova senha:\n")
        if len(novaSenha) == 6:
            senha = novaSenha
            print("Senha alterada com sucesso!\nNescessário efetuar Login novamente: ")
            acesso_liberado = False
            main()
        else:
            print("A senha deve conter 6 digitos!")
            alterarSenha()
    else:
        print("Senha incorreta!")
        alterarSenha()

def sacar(valor_saque: float):
    global saldo
    if valor_saque > saldo:
        print("Saldo Insuficiente")
    else:
        saldo = saldo - valor_saque
        print("Saque realizado com sucesso")

def depositar(valor_deposito: float):
    global saldo
    if valor_deposito > 0:
        saldo = saldo + valor_deposito
        print("Depósito realizado com sucesso")
    else:
        print("Valor de depósito inválido")

def versaldo():
    global saldo
    print(f"Saldo atual: R${saldo}")

def login():
    global senha
    global usuario
    global acesso_liberado

    user = input("Digite o CPF: ")
    password = input("Digite a senha: ")

    if user == usuario and password == senha:
        acesso_liberado = True
        print("Acesso Liberado")
    else:
        acesso_liberado = False
        print("CPF ou senha incorretos!")

def main():
    global acesso_liberado
    if acesso_liberado == True:
        while acesso_liberado == True:
            opcao: str = input("Selecione a operação: \nSacar: 1\nDepositar: 2\nVer Saldo: 3\nAlterar Senha: 4\nSair: s\n")
            match opcao:

                case "1":
                    valor = float(input("Informe o valor do saque: "))
                    sacar(valor)
                    versaldo()
                case "2":
                    valor = float(input("Informe o valor do depósito: "))
                    depositar(valor)
                    versaldo()
                case "3":
                    versaldo()
                case "4":
                    alterarSenha()
                case "s":
                    acesso_liberado = False
                    print("Logout efetuado com sucesso!")
                case _:
                    print("Opção incorreta!")
                    main()
    else:
        print("Efetue o login")
        login()
        main()

main()

