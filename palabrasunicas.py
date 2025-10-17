frase = input("Ingrese una frase: ").lower()
palabras = set(frase.split())
resultado = sorted(palabras)
print(resultado)
