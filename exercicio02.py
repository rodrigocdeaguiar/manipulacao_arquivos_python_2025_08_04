
"""Ler e imprimir conteúdo do arquivo
Crie um programa que leia e imprima o conteúdo do arquivo mensagem.txt."""

arquivo = open("mensagem.txt", "r")

conteudo = arquivo.read()

print(conteudo)

arquivo.close

