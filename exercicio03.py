"""Acrescentar conteúdo
Modifique o arquivo mensagem.txt para incluir mais duas linhas, sem apagar as anteriores."""

linhas = ["Linha 1\n", "Linha 2\n"]

arquivo = open("mensagem.txt", "a")

arquivo.writelines(linhas)


