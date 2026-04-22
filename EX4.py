fila = []

fila.append(3)
fila.append(6)
fila.append(9)

print("Primeiro número da fila:", fila[0])

fila.pop(0)
print("Novo primeiro número da fila:", fila[0])

fila.pop(0)
fila.pop(0)

pilhaVazia = len(fila) == 0
print(f"A fila está vazia? - {pilhaVazia}")
