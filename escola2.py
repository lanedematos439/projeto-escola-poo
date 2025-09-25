def biblioteca():
    print("------RESERVA DE DATASHOW------")
    resposta = print(input("Bom dia professor, você deseja reservar o datashow? "))
    if resposta == 'sim':
        print(" ---------- TABELA DOS HORARIOS --------- \n")
        print("1 - 7 as 9")
        print("2 - 9 as 11 ")
        print("3 - 13 as 15")
        print("4 - 16 as 16:40 ")
    else:
        print("Tudo bem. Se desejar reservar no futuro fale conosco!")

    escolhido = int(input("Escolha o horário conforme a tabela: "))

    if escolhido == 1:
        print("Você escolheu o horário: 7 as 9.")
    elif escolhido == 2:
        print("Você escolheu o horário: 9 as 11.")
    elif escolhido == 3:
        print("Você escolheu o horário: 13 as 15.")
    elif escolhido == 4:
        print("Você escolheu o horário: 16 as 16:40.")
        print("Parabéns pela escolha! Reserva finalizada!")
    else:
        print("Digite um horário válido!")

biblioteca()