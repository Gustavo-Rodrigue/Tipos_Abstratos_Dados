fila = []

n1 = str(input("Escreva um nome: "))
fila.append(n1)
n2 = str(input("Escreva um nome: "))
fila.append(n2)
n3 = str(input("Escreva um nome: "))
fila.append(n3)

print("Próximo paciente:", fila[0])

atendido = fila.pop(0)
print("Atendido:", atendido)

print("Próximo paciente:", fila[0])

fila.pop(0)
fila.pop(0)

pilhaVazia = len(fila) == 0
print(f"A fila está vazia? - {pilhaVazia}")