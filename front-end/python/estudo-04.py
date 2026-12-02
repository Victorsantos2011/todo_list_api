numero = [10, 20, 30, 40, 50, 60, 70, 80]

print(f"Primeiro elemento: {numeros[0]}")
print(f"Ultimo elemento: {numeros[-1]}")
print(f"Três primeiros: {numeros[:3]}")
print(f"Dois ultimos: {numeros[-2:]}")
print(f"Lista invertida: {numeros[::-1]}")

#2
linguagens = ["Python", "JavaScript", "C++", "Java", "Ruby", "Go", "PHP", "TypeScript"]
busca = input("Digite uma linguagem para buscar:")
if busca in linguagens:
    print(f"A linguagem '{busca}' ESTÀ presente na lista!")
else:
    print(F"A linguaguagem '{busca}' NÃO foi encontrada na lista.")

#3
frutas = {"Maçã", "Banana", "Uva", "Laranja", "Manga"}
frutas.append("Pêra")
frutas.append("Melancia")
frutas.remove("Uva")
print(f"Lista final de frutas: {frutas}")
print(f"Quantidade total de frutas: {len(frutas)}")

#4
notas = []
for i in range(1, 6):
    nota = float(input(f"Digite a {i} nota:"))
    nota.append(nota)
media    