somador = 0
repetir = True

while repetir:
    valor = input("Digite um número para somar (ou S para encerrar): ")

    # upper = transforma texto minusculo para maiusculo
    # lower = transforma texto maiusculo para minusculo

    # isdigit = é uma função para verificar o que foi digitado é APENAS números

    if valor.upper() == "S":
        repetir = False
    elif valor.isdigit():
        somador+= int(valor)
        print(somador)
    else:
        print("Entrada inválida! Digite apenas números")
        
print("Total:", somador)