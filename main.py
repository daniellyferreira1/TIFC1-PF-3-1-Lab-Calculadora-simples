continuar = "s"

while continuar.lower() == "s":
    print("=== Calculadora ===")
    print("1 - Adição")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")

    operacao = input("Escolha a operação: ")
    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))

    if operacao == "1":
        resultado = num1 + num2
        print("Resultado:", resultado)
    elif operacao == "2":
        resultado = num1 - num2
        print("Resultado:", resultado)
    elif operacao == "3":
        resultado = num1 * num2
        print("Resultado:", resultado)
    elif operacao == "4":
        if num2 == 0:
            print("Não é possível dividir por zero.")
        else:
            resultado = num1 / num2
            print("Resultado:", resultado)
    else:
        print("Operação inválida.")

    continuar = input("Deseja fazer outra operação? (s/n): ")
    