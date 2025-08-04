"""Desafio bônus: salvar notas
Crie um programa que:
Peça o nome do aluno
Peça 3 notas
Salve no arquivo notas.txt no seguinte formato:
Nome: João - Notas: 7.5, 8.0, 6.5
"""

nome = input("Digite o nome do aluno: ")

notas = []

for k in range(3):
    nota = -1
    while nota < 0 or nota > 10:
        nota = float(input(f"Digite a nota {k+1} do aluno {nome}: "))
    notas.append(nota)
    

with open("notas.txt", "w") as arquivo:
    arquivo.write(f"{nome} = {notas[0]}, {notas[1]}, {notas[2]}")

