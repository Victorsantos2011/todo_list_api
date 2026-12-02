#1
base = 5
height = 3
rectangule_area = base * height
 
print("The retangule area is:", rectangule_area)
 
#2
celsius_temperature = 100
fahrenheit_temperature = (celsius_temperature * 9 / 5) + 32
print("Temperature in Fahrenheit:", fahrenheit_temperature)
 
#3
purchase_amount = 45
paid_amount = 50
change_amount = paid_amount - purchase_amount
print("The change is:", change_amount)
 
#4
weight_kg = 100
height_m = 1.84
body_mass_index = weight_kg / ( height_m * height_m)
print("Body Mass Index:", body_mass_index)
 
#5
first_value = 4
second_value = 7
third_value = 10
total_sum = first_value + second_value + third_value
average_value = total_sum / 3
print("Sum:", total_sum)
print("Average:", average_value)
 
#6
product_name = "Shirt"
product_price = 49.00
stock_quantity = 15
on_sale = True
print(type(product_name))
print(type(product_price))
print(type(stock_quantity))
print(type(on_sale))
 
#7
total_minutes = 135
hours = total_minutes // 60
remaining_minutes = total_minutes % 60
print(total_minutes, "minutos equivalem a", hours, "h e", remaining_minutes, "min")
 
#8
grade1 = 8.0
weight1 = 2
grade2 = 6.0
weight2 = 3
weighted_average = ((grade1 * weight1) + (grade2 * weight2)) / (weight1 + weight2)
print("A media ponderada e:", weighted_average)
 
#9
a = 10
b = 25
print("Antes da troca - A:", a , "e B:", b)
auxiliar = a
a = b
b = auxiliar
print("Depois da troca - A:", a, "e B:", b)
 
#10
value = "45"
print("1 - Valor:", value, "| Tipo:", type(value))
value = int(value)
print("2 - Valor:", value, "| Tipo:", type(value))
value = float(value)
print("3 - Valor:", value, "| Tipo:", type(value))
value = str(value)
print("4 - Valor:", value, "| Tipo:", type(value))
 
#Desafio Final - Ficha de cadastro
 
nome_da_pessoa = "Leandro"
 
idade_da_pessoa = "39"
idade_da_pessoa = int(idade_da_pessoa)
 
peso_da_pessoa = 100
altura_da_pessoa = 1.84
IMC_da_pessoa = round(peso_da_pessoa  / ( altura_da_pessoa * altura_da_pessoa ))
 
eh_maior_de_idade = idade_da_pessoa >= 18
 
print("---FICHA DE CADASTRO---")
print("Nome:", nome_da_pessoa, "| Tipo:", type(nome_da_pessoa))
print("Idade:", idade_da_pessoa, "| Tipo:", type(idade_da_pessoa))
print("Peso:", peso_da_pessoa, "kg" "| Tipo:", type(peso_da_pessoa))
print("Altura:", altura_da_pessoa, "cm" "| Tipo:", type(altura_da_pessoa))
print("IMC:", IMC_da_pessoa, "| Tipo:", type(IMC_da_pessoa))
print("Maior de idade:", eh_maior_de_idade, "| Tipo:", type(eh_maior_de_idade))
 
 