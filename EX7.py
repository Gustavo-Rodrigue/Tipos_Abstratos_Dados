pilha = []

pilha.append(101)
pilha.append(202)
pilha.append(303)

print(f"Próxima chamada: {pilha[-1]}")

atendida = pilha.pop()
print(f"Chamada atendida: {atendida}")

print(f"Nova chamada no topo: {pilha[-1]}")

pilha.pop()
pilha.pop()

print(f"Ainda há chamadas? {len(pilha) > 0}")