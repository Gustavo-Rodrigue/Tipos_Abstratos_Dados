lista = []


def Empilhar(Num1,Num2,Num3):
    lista.append(Num1)
    lista.append(Num2)
    lista.append(Num3)

    return lista[-1]

def Desempilhar():
    lista.pop()

    return lista[-1]

def Verificar():
    if len(lista) == 0:
        print("Pilha Vazia")
    else:
        print(f"Sua pilha possui os elementos {lista}")


Verificar()
print(f"O valor no topo da Pilha é {Empilhar(5,10,15)}")
print(f"O novo valor no topo da lista é {Desempilhar()}")
Verificar()

