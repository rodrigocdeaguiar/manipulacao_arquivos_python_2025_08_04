"""Ler linha por linha
Crie um programa que leia mensagem.txt e imprima cada linha separadamente, com numeração:"""

with open("mensagem.txt", "r") as arquivo:
    linhas = arquivo.readlines()

for i, linha in enumerate(linhas, start=1):
    print(f"Linha {i}: {linha.strip()}")
    