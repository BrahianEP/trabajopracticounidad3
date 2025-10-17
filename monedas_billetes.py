def calcular_vuelto(total, pagado):
    if pagado < total:
        print("Error: dinero insuficiente.")
        return
    
    vuelto = pagado - total
    print("Vuelto total: $", vuelto)
    
    denominaciones = [1000, 500, 200, 100, 50, 10, 5, 2, 1]
    for d in denominaciones:
        cantidad = vuelto // d
        if cantidad > 0:
            print(f"${d}: {cantidad}")
        vuelto %= d

total = int(input("Ingrese el total de la compra: "))
pagado = int(input("Ingrese el importe abonado: "))
calcular_vuelto(total, pagado)