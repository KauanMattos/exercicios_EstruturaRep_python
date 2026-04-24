acao = True

while acao:
    print("CALCULADORA")
    print("1 - Somar")
    print("2 - Subtrair")
    print("3 - Multiplicar")
    print("4 - Dividir")
    print("5 - Sair")
    #isalpha(): verificar se existi apenas texto
    opcao = input("\nEscolha uma opção (1 até 5): ")
    if not opcao.isdigit():
        print("Digite apenas números")
        continue 
    
    opcao = int(opcao)

    if opcao == 5:
        print("Encerrando")
        acao == False
    elif 1 <= opcao <= 4:
        n1 = float(input("Digite o 1° número: "))
        n2 = float(input("Digite o 2° número: "))
        match opcao:
            case 1:
                res = n1 + n2
                print("\nResultado", res)
            case 2:
                print(f"\nResultado: {n1-n2}")
            case 3:
                print(f"\nResultado: {n1*n2}")
            case 4:
                if n2 != 0:
                    print(f"\nResultado: {n1/n2}")

                else:
                    print("Erro! Não é possível dividir por zero")

    else:
        print("\nOpção inválida!")