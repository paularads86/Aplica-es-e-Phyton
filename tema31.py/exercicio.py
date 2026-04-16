materia = ['portugues \n', 'biologia \n', 'quimica \n']

with open("materia.txt", "w") as arquivo:
    arquivo.write("minhas disciplinas: \n")
    for i, d in enumerate(materia, 1):
        arquivo.write(f'{i}. {d}\n')
    
with open("materia.txt", 'r') as arquivo:
    print(arquivo.read())

    
