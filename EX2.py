lista = []


def Empilhar(Num1,Num2,Num3):
    lista.append(Num1)
    lista.append(Num2)
    lista.append(Num3)


def Desempilhar():
    lista.pop()


def Verificar():
    if len(lista) == 0:
        print("A Pilha Está Vazia")
    else:
        print(f"Sua pilha possui os elementos {lista}")


Verificar()
Empilhar(5,10,15)
print(f"O valor no topo da Pilha é {lista[-1]}")
Desempilhar()
print(f"O novo valor no topo da lista é {lista[-1]}")

while len(lista) != 0:
    Desempilhar()

Verificar()
