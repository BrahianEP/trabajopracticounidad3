def menor_unico(a, b, c):
    menor = min(a, b, c)
    if [a, b, c].count(menor) == 1:
        return menor
    else:
        return -1 
    
a = int(input("Ingresar un número: "))
b = int(input("Ingresar un número: "))
c = int(input("Ingresar un número: "))

resultado = menor_unico(a, b, c)
print("Resultado", resultado)