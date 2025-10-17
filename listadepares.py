N = int(input("Ingrese un número N: "))
pares = [i for i in range(1, N + 1) if i % 2 == 0]

print("Primeros 5:", pares[:5])
print("Últimos 5:", pares[-5:])