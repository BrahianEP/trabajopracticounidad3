def dias_mes(dia, mes, año):
    if mes in [1, 3, 5, 7, 8, 10, 12]:
        return 31
    elif mes in [4, 6, 9, 11]:
        return 30
    elif mes == 2:
        if (año % 400 == 0) or (año % 4 == 0 and año % 100 != 0):
            return 29
        else:
            return 28
    else:
        return "Mes inválido"

dia = int(input("Ingrese el día: "))
mes = int(input("Ingrese el mes: "))
año = int(input("Ingrese el año: "))

print("El mes tiene", dias_mes(dia, mes, año), "días.")