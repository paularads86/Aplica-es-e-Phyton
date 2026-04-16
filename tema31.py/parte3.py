with open("teste1.txt", "w+") as arquivo:
    arquivo.write("Paula e Manu \n")
    arquivo.write("Eu te amo! \n")

    arquivo.seek(0)
    conteudo = arquivo.read()
    print(conteudo)

precos = [200, 300, 100, 500, 400, 600]
with open ("teste1.txt", "a") as arquivo:
    for preco in precos:
        arquivo.write(str(preco) + '\n')
    

   