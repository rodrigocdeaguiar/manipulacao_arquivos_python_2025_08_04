
"""Criar um arquivo e escrever uma frase
Crie um programa que escreva a frase "Arquivo criado com sucesso!" no arquivo mensagem.txt."""

arquivo = open("mensagem.txt", "w")

arquivo.write("Mensagem criada com sucesso!\n")

arquivo.close()

