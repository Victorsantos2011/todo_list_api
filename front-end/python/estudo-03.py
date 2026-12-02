#1
n = int(input(f"Digite um numero: "))
for i in range(1 , 11):
    print(f"{n} x {i} = {n * i}")
 
#2
n = int(input("Quantos numeros voce deseja digitar?"))
soma = 0
for i in range(1, n + 1):
    numero = float(input(f"Digite o {i} numero: "))
    soma = soma + numero
media = soma / n
 
print("\n--- RESULTADOS ---")
print(f"Soma total: {soma:.2f}")
print(f"Media:      {media:.2f}")
 
#3
primeiro = float(input("Digite o 1º numero: "))
maior = primeiro
menor = primeiro
for i in range(2, 11):
   numero = float(input(f"Digite o {i}º numero: "))
   if numero > maior:
      maior = numero
   if numero < menor:
      menor = numero
 
print("\n--- RESULTADOS ---")
print(f"Maior valor digitado: {maior}")
print(f"Menor valor digitado: {menor}")
   
#4
numero = int(input("Digite um numero inteiro positivo: "))
if numero <= 1:
   primoSIM = False
else:
   primoSIM = True
   for i in range(2, numero):
       if numero % i == 0:
          primoSIM = False  
          break    
if primoSIM:
   print(f"O numero {numero} eh PRIMO!")
else:
   print(f"O numero {numero} NAO eh PRIMO!")      
 
#5
opcao = -1
while opcao != 0:
   print("\n --- CALCULADORA ---")
   print("1 - SOMAR")
   print("2 - SUBTRAIR")
   print("3 - MULTIPLICAR")
   print("4 - DIVIDIR")
   print("0 - SAIR")
 
   opcao = int(input("Escolha uma opcao: "))
   
   if opcao == 0:
      print("\n Saindo da calculadora...Ate logo")
   elif opcao in [1, 2, 3, 4]:
      num1 = float(input("Digite o primeiro numero: "))
      num2 = float(input("Digite o segundo numero: "))
      if opcao == 1:
         print(f"Resultado: {num1} + {num2} = {num1 + num2}")
      elif opcao == 2:
         print(f"Resultado: {num1} - {num2} = {num1 - num2}")
      elif opcao == 3:
         print(f"Resultado: {num1} * {num2} = {num1 * num2}")
      elif opcao == 4:
         if num2 != 0:
            print(f"Resultado: {num1} / {num2} = {num1 / num2}")
         else:
            print("ERRO: Nao é possivel dividir por zero!")
   else:
      print("Opção invalida. Tente novamente!")
 
#6
import random
numero_secreto = random.randint(1, 10)
palpite = 0
tentativas = 0
print("--- JOGO DA ADIVINHAÇÃO ---")
print("Tente adivinhar o numero que pensei (entre 1 e 10)!")
while palpite != numero_secreto:
   palpite = int(input("\n Digite seu palpite: "))
   tentativas += 1
   if palpite < numero_secreto:
      print("Muito baixo! Tente um numero maior.")
   elif palpite > numero_secreto:
      print("Muito alto! Tente um numero menor.")
   else:
      print(f"\n Parabens! Voce acertou o numero {numero_secreto} em {tentativas} tentativas(s)!")
 
#7
dias = ["Segunda-feira", "Terca-feira", "Quarta-feira", "Quinta-feira", "Sexta-feira"]
total = 0.0
maior_venda = 0.0
menor_venda = 0.0
dias_maior = []
dias_menor = []
for i, dia in enumerate(dias):
    venda = float(input(f"Digite o valor das vendas de {dia} (R$): "))
    total += venda    
    if i == 0:
        maior_venda = venda
        menor_venda = venda
        dias_maior = [dia]
        dias_menor = [dia]
    else:
        if venda > maior_venda:
            maior_venda = venda
            dias_maior = [dia]  
        elif venda == maior_venda:
            dias_maior.append(dia)    
        if venda < menor_venda:
            menor_venda = venda
            dias_menor = [dia]
        elif venda == menor_venda:
            dias_menor.append(dia)  
media_diaria = total / 5
str_dias_maior = ", ".join(dias_maior)
str_dias_menor = ", ".join(dias_menor)
print("\n--- RELATORIO DE VENDAS DA SEMANA ---")
print(f"Total da semana: R$ {total:10.2f}")
print(f"Media diaria:    R$ {media_diaria:10.2f}")
print(f"Maior venda:     R$ {maior_venda:10.2f} ({str_dias_maior})")
print(f"Menor venda:     R$ {menor_venda:10.2f} ({str_dias_menor})")
 
#8
n = int(input("Quantos termos da sequencia de Fibonacci voce quer ver? "))
if n <= 0:
    print("Por favor, digite um numero maior que zero.")
elif n == 1:
    print("0")
else:
    termo1 = 0
    termo2 = 1    
    print("\n--- SEQUENCIA DE FIBONACCI ---")
    print(termo1, end=" -> ")
    print(termo2, end="")    
    for i in range(3, n + 1):
        proximo = termo1 + termo2
        print(f" -> {proximo}", end="")        
        termo1 = termo2
        termo2 = proximo    
    print("\n--- FIM ---")
 
#9
quantidade = int(input("Quantos numeros voce deseja informar? "))
pares = 0
impares = 0
for i in range(1, quantidade + 1):
    numero = int(input(f"Digite o {i}º numero inteiro: "))    
    if numero % 2 == 0:
        pares += 1
    else:
        impares += 1
print("\n--- RESUMO DOS NUMEROS ---")
print(f"Total de numeros digitados: {quantidade}")
print(f"Quantidade de PARES:   {pares}")
print(f"Quantidade de IMPARES: {impares}")
 
#10
SENHA_CORRETA = "leandro123"
tentativas_restantes = 3
print("--- SISTEMA DE ACESSO ---")
while tentativas_restantes > 0:
    senha = input("Digite a senha de acesso: ")    
    if senha == SENHA_CORRETA:
        print("\n[SUCESSO] Acesso liberado! Bem-vindo ao sistema.")
        break
    else:
        tentativas_restantes -= 1        
        if tentativas_restantes > 0:
            print(f"Senha incorreta! Voce ainda tem {tentativas_restantes} tentativa(s).\n")
        else:
            print("\n[BLOQUEADO] Numero maximo de tentativas excedido! Sistema bloqueado.")
 