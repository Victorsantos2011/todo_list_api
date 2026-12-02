#PARTE 2
 
#1
numero = float(input("Digite um numero: "))
if numero > 0:
    print("E um numero positivo.")
elif numero < 0:
    print("E um numero negativo")
else:
    print("Seu numero é zero.")
 
#2
numero = int(input("Digite um numero inteiro: "))
if numero % 2 == 0:
    situacao = "PAR"
else:
    situacao = "IMPAR"
print(f"O numero {numero} e {situacao}.")
situacao_ternaria = "PAR" if numero % 2 == 0 else "IMPAR"
print(f"(Versao ternaria) O numero {numero} e {situacao_ternaria}.")
 
#3
compra = float(input("Digite o valor total da compra (R$): "))
if compra >=500.01:
    desconto_percentual = 20
elif compra >=200.01:
    desconto_percentual = 10
else:
    desconto_percentual = 0
valor_desconto = compra * (desconto_percentual / 100)
valor_final = compra - valor_desconto
 
print("\n--- RESUMO DA COMPRA ---")
print(f"Valor original: R$ {compra:.2f}")
print(f"Desconto:      {desconto_percentual}% (R$ {valor_desconto:.2f})")
print(f"Valor final:   R$ {valor_final:.2f}")
 
#4
triangulo_lado1 = float(input("Digite o comprimento do lado 1: "))
triangulo_lado2 = float(input("Digite o comprimento do lado 2: "))
triangulo_lado3 = float(input("Digite o comprimento do lado 3: "))
if triangulo_lado1 == triangulo_lado2 and triangulo_lado2 == triangulo_lado3:
    tipo = "EQUILATERO (todos os lados iguais)"
elif triangulo_lado1 == triangulo_lado2 or triangulo_lado1 == triangulo_lado3 or triangulo_lado2 == triangulo_lado3:
    tipo = "ISOSCELES (dois lados iguais)"
else:
    tipo = "ESCALENO (todos os lados diferentes)"
print(f"\nO triangulo e: {tipo}")
 
#5
ano = int(input("Digite um ano para verificar: "))
if (ano % 4 == 0 and ano % 100 !=0) or (ano % 400 == 0):
    print(f"O ano {ano} e BISSEXTO!")
else:
    print(f"O ano {ano} NAO e BISSEXTO.")
 
#6 ---
 
#7
n1 = float(input("Digite a primeira nota (peso 2): "))
n2 = float(input("Digite a segunda nota (peso 3): "))
n3 = float(input("Digite a terceira nota (peso 5): "))
if (n1 < 0 or n1 > 10) or (n2 < 0 or n2 > 10) or (n3 < 0 or n3 > 10):
    print("\nERRO: Todas as notas devem estar entre 0 e 10!")
else:
    media = (n1 * 2 + n2 * 3 + n3 * 5) / 10    
    print("\n--- RESULTADO ESCOLAR ---")
    print(f"Media final: {media:.2f}")
    if media >= 7.0:
        print("Situacao: APROVADO! Parabens!")
    elif media >= 5.0:
        print("Situacao: RECUPERACAO.")
        nota_necessaria = 10 - media
        print(f"Voce precisa tirar {nota_necessaria:.2f} na prova de recuperacao.")
    else:
        print("Situacao: REPROVADO.")
 