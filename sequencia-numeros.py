import sys

try:
    while True:
        numero1, numero2, numero3, numero4 = input('').split()
        
        # Converter para inteiros
        numeros = [int(numero1), int(numero2), int(numero3), int(numero4)]
        
        # Contar positivos e calcular soma
        quantidade_positivos = 0
        soma_positivos = 0
        
        for numero in numeros:
            if numero > 0:
                quantidade_positivos += 1
                soma_positivos += numero
        
        # Imprimir resultado
        print(f"Número de positivos lidos: {quantidade_positivos}")
        print(f"Soma dos números positivos: {soma_positivos}")
        
except EOFError:
    # Programa termina quando não há mais entrada
    pass
