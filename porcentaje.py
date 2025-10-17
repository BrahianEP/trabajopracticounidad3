def actualizar_precios(diccionario, porcentaje):
    return {producto: round(precio * (1 + porcentaje / 100), 2) for producto, precio in diccionario.items()}

productos = {'pan': 100, 'leche': 200}
porcentaje = float(input("Ingrese el porcentaje de aumento: "))
print("Precios actualizados:", actualizar_precios(productos, porcentaje))
