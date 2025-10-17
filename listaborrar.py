original = ["Ana", "Juan", "Pedro", "Lucía", "Sofía", "Mario"]
eliminar = ["Pedro", "Sofía"]

resultado = [nombre for nombre in original if nombre not in eliminar]

print("Lista original:", original)
print("A eliminar:", eliminar)
print("Lista resultante:", resultado)