arquivo = open("arquivo.txt", "r")

conteudo = arquivo.read()

print(conteudo)

linha = arquivo.readline

linhas = arquivo.readlines

arquivo.close()