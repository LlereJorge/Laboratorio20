def calcular_impuesto():
    ingreso_mensual = float(input("Ingreso mensual: "))
    ingreso_anual = ingreso_mensual * 14

    tramos = [
        (0, 20000, 0.00),
        (20000, 50000, 0.10),
        (50000, 100000, 0.20),
        (100000, float('inf'), 0.30)
    ]

    impuesto_total = 0
    restante = ingreso_anual

    print("\nCálculo por tramos:")
    for i, (inicio, fin, tasa)  in enumerate(tramos):
        if restante <= 0:
            break
        base_imponible = min(restante, fin - inicio) if fin != float('inf') else restante
        if base_imponible <= 0:
            continue
        impuesto_tramo = base_imponible * tasa
        impuesto_total += impuesto_tramo
        print(f"Tramo {i+1} ({inicio} - {fin}): {base_imponible:.2f} × {tasa*100}% = {impuesto_tramo:.2f}")
        restante -= base_imponible

    tasa_efectiva = (impuesto_total / ingreso_anual) * 100 if ingreso_anual > 0 else 0

    print(f"\nTotal impuestos anuales: {impuesto_total:.2f}")
    print(f"Ingreso anual: {ingreso_anual:.2f}")
    print(f"Tasa efectiva: {tasa_efectiva:.2f}%")

if __name__ == "__main__":
    calcular_impuesto()
