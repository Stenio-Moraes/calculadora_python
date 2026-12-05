
# CALCULADORA EM PYTHON

print("==========================")
num1 = float(input("Digite o Primeiro Numero: "))
print("==========================")
operacao = input(
    "OPERAÇÕES DISPONIVEIS:\n1. Soma\n2. Subtração\n3. Divisão\n4. Multiplicação\n5. Porcentagem\n6. Pontecia\n7. Raiz Quadrada\n8. Fatorial\nDIGITE UMA DAS OPERAÇÕES ACIMA (O número da operação):\n "
    )
if operacao != "7" and operacao != "8":
    print("==========================")
    num2 = float(input("Digite o Segundo Numero: "))
    print("==========================")

# CALCULOS
if operacao == "1":
    operacao_simbolo = "+"
    resultado = num1 + num2

elif operacao == "2":
    operacao_simbolo = "-"
    resultado = num1 - num2

elif operacao == "3":
    operacao_simbolo = "/"
    if num2 != 0:
        resultado = num1 / num2
    else:
        print("Não é possível dividir por zero!")
        resultado = None

elif operacao == "4":
    operacao_simbolo = "*"
    resultado = num1 * num2

elif operacao == "5":
    operacao_simbolo = "%"
    resultado = (num1 / 100) * num2

elif operacao == "6":
    operacao_simbolo = "**"
    resultado = num1 ** num2

elif operacao == "7":
    operacao_simbolo = "Raiz de"
    resultado = num1 ** 0.5

elif operacao == "8":
    operacao_simbolo = "!"
    resultado = num1
    num1 = num1 - 1
    while num1 > 1: 
       resultado = resultado * num1
       num1 = num1 - 1

# ERROS
else:
    print("Operação inválida!")
    resultado = None

# MOSTRA CALCULOS // NUM1 + Operacao + NUM2 // ou // NUM1 + Operacao
if operacao != "7" and operacao != "8":
    print("==========================")
    print("Calculo de:", num1, operacao_simbolo, num2)
elif operacao == "7":
    print("==========================")
    print("Calculo de", operacao_simbolo, num1)
elif operacao == "8":
    print("==========================")
    print("Calculo de:", num1,operacao_simbolo)
    
# RESULTADOS
if resultado is not None:
    print("==========================")
    print("Resultado:", resultado)
    print("==========================\n")