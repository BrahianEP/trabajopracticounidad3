import datetime

def fecha_completa(fecha):
    dias_semana = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
    meses = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
             "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"]
    
    try:
        dia, mes, año = fecha
        fecha_dt = datetime.date(año, mes, dia)
        nombre_dia = dias_semana[fecha_dt.weekday()]
        nombre_mes = meses[mes - 1]
        return f"{nombre_dia} {dia} de {nombre_mes} de {año}"
    except Exception as e:
        return f"⚠️ Error: {e}"

print(fecha_completa((17, 10, 2025)))
