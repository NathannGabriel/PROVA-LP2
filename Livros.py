with open ("livros.txt","r") as arquivo:
    conteudo = arquivo.read()
    print(conteudo)
Livros = []
with open ("livros.txt","r+") as arquivo:
    input ("Uma nota de avaliação entre 0 e 10 para cada um dos filmes seguindo a sequencia e seu status como 'lido','lendo','na fila' : ")
    