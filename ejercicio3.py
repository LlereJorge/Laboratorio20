def calcular_salario():
    salario_base = float(input("Ingrese salario base: "))
    horas_extras = int(input("Ingrese horas extras: "))
    pago_hora_extra = float(input("Ingrese pago por hora extra: "))
    bono = float(input("Ingrese bono: "))
    afp = float(input("Porcentaje AFP (%): "))
    salud = float(input("Porcentaje salud (%): "))

    salario_bruto = salario_base + (horas_extras * pago_hora_extra) + bono
    descuento_afp = salario_base * (afp / 100)
    descuento_salud = salario_base * (salud / 100)
    descuentos_totales = descuento_afp + descuento_salud
    salario_neto = salario_bruto - descuentos_totales

    print("\n--- Resultados ---")
    print(f"Salario bruto: {salario_bruto:.2f}")
    print(f"Descuentos totales: {descuentos_totales:.2f}")
    print(f"Salario neto: {salario_neto:.2f}")

if __name__ == "__main__":
    calcular_salario()

        