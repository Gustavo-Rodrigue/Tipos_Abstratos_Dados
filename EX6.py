fila = []

fila.append("documento1.pdf")
fila.append("relatorio.docx")
fila.append("imagem.png")

print("Primeiro documento:", fila[0])

impresso = fila.pop(0)
print("Documento impresso:", impresso)

print("Próximo da fila:", fila[0])

fila.pop(0)
fila.pop(0)

doc = len(fila) > 0
print(f"Ainda há documentos na fila? - {doc}")