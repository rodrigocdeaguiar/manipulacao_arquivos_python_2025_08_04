arquivo = open("arquivo.txt", "w")

linhas = ["Linha 1\n", "Linha 2\n", "Linha 3\n", "Linha 4\n", "Linha 5\n", "Linha 6\n"]

arquivo.writelines(linhas)

arquivo.close()