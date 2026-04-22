Documento=[]
Apagar=[]
Refazer=[]

def Undo(palavra):
    Refazer.pop()
    Apagar.append(palavra)
    Documento.pop()

def Redo(palavra):
    Refazer.append(Apagar[-1])
    Documento.append(palavra)
    Apagar.pop()



print("Caso queira apagar digite(0). \nCaso queira refazer digite(0). \nCaso queira parar e ver seu texto Digite(2)")
    
while True:
    palavra = input("Digite uma palavra: \n>>>")
    if palavra == 0:
        Apagar(palavra)
        continue
    elif palavra == 1:
        Refazer(palavra)
        continue
    elif palavra == 2:
        break
    else:
        Documento.append(palavra)
        continue

print(Documento)