def Secretaria():
    print("-------FAÇA SEU CADASTRO AQUI!--------")
    
    nome = input("Aluno, digite seu nome: ")
    cpf = int(input("Digite seu cpf: "))
    rg = int(input("Digite seu RG: "))
    NomePai = input("Digite o nome do seu pai: ")
    NomeMae = input("Digite o nome da sua mãe: ")
    EscolaAnt = input("Digite o nome da sua antiga escola: ")
    DataNasc = input("Digite sua data de nascimento: ")

    print("Seu nome é: ", nome)
    print("Seu CPF é: ", cpf)
    print("Seu RG é: ", rg)
    print("O nome do seu pai é: ", NomePai)
    print("O nome da sua mãe é: ", NomeMae)
    print("Sua escola antiga é: ", EscolaAnt)
    print("Sua data de nascimento é: ", DataNasc)

    print("Cadastro Concluido!")
    

def exibircursos():
    print("Escolha seu curso: \n")
    print("1 - Desenvolvimento de Sistemas")
    print("2 - Finanças")
    print("3 - Administração")
    print("4 - Enfermagem")

    escolhido = int(input("Escolha seu curso conforme ele está numerado: "))

    if escolhido == 1:
        print("Você escolheu Desenvolvimento de Sistemas")
    elif escolhido == 2:
        print("Você escolheu Finanças")
    elif escolhido == 3:
        print("Você escolheu Administração")
    elif escolhido == 4:
        print("Você escolheu Enfermagem")
        print("Parabéns pela escolha! Cadastro finalizado!")
    else:
        print("Digite um número válido!")

def classificacaopornota():
    print("------- CLASSIFICAÇÃO PELAS NOTAS -------")
    n1 = int(input("Digite sua nota do primeiro bimestre: "))
    n2 = int(input("Digite sua nota do segundo bimestre: "))
    n3 = int(input("Digite sua nota do terceiro bimestre: "))
    n4 = int(input("Digite sua nota do quarto bimestre: "))

    media = (n1 + n2 + n3 + n4) / 4
    print("Sua média é: ", media)

    if media >= 7:
        print("Você está classificada para concorrer às vagas! ")
    else:
        print("Você não está apta para concorrer.")

Secretaria()
exibircursos()
classificacaopornota()


git config --global user.email "lanedematos439@gmail.com"
git config --global user.name "lanedematos439"