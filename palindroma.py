def es_palindroma(texto):
    texto = texto.lower()
    texto = ''.join(c for c in texto if c.isalnum()) 
    return texto == texto[::-1]

frase = input("Ingrese una palabra o frase: ")
print("¿Es palíndroma?", es_palindroma(frase))
